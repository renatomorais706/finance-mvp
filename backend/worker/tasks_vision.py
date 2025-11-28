import os
import tempfile
import json
from celery import shared_task
from google.cloud import storage, vision
from google.api_core.exceptions import GoogleAPIError
from sqlalchemy.exc import SQLAlchemyError

from app.database import SessionLocal
from app import crud

@shared_task(bind=True, name="process_receipt_googlevision")
def process_receipt_googlevision(self, comprovante_id: str, gcs_key: str):
    storage_client = storage.Client()
    vision_client = vision.ImageAnnotatorClient()

    tmp_file = None
    db = SessionLocal()
    try:
        bucket_name = os.environ.get("GCS_BUCKET_NAME", "finance-mvp-comprovantes")
        bucket = storage_client.bucket(bucket_name)
        blob = bucket.blob(gcs_key)
        if not blob.exists():
            comp = crud.update_comprovante_status(db, comprovante_id, "erro")
            comp.meta = {"error": "blob_not_found", "gcs_key": gcs_key}
            db.add(comp); db.commit()
            raise FileNotFoundError(f"Blob {gcs_key} not found in bucket {bucket_name}")

        fd, tmp_path = tempfile.mkstemp(suffix=os.path.splitext(gcs_key)[1] or ".bin")
        os.close(fd)
        tmp_file = tmp_path
        blob.download_to_filename(tmp_file)

        with open(tmp_file, "rb") as f:
            content = f.read()
        image = vision.Image(content=content)

        response = vision_client.document_text_detection(image=image)
        if response.error.message:
            comp = crud.update_comprovante_status(db, comprovante_id, "erro")
            comp.meta = {"error": "vision_error", "message": response.error.message}
            db.add(comp); db.commit()
            return {"ok": False, "error": response.error.message}

        full_text = ""
        if response.full_text_annotation and response.full_text_annotation.text:
            full_text = response.full_text_annotation.text

        pages_meta = []
        for page in getattr(response, "full_text_annotation", {}).pages or []:
            page_text = ""
            for block in page.blocks:
                for paragraph in block.paragraphs:
                    for word in paragraph.words:
                        for symbol in word.symbols:
                            page_text += symbol.text
                            if symbol.property and getattr(symbol.property, "detected_break", None):
                                page_text += " "
                    page_text += " "
            pages_meta.append({"page_number": len(pages_meta)+1, "text_snippet": (page_text[:200] if page_text else "")})

        try:
            comp = crud.update_comprovante_status(db, comprovante_id, "processado")
            comp.arquivo_url = gcs_key
            comp.meta = {"text": full_text, "pages": pages_meta}
            db.add(comp); db.commit(); db.refresh(comp)
        except SQLAlchemyError as e:
            db.rollback()
            raise

        return {"ok": True, "comprovante_id": comprovante_id}
    except GoogleAPIError as ge:
        try:
            comp = crud.update_comprovante_status(db, comprovante_id, "erro")
            comp.meta = {"error": "google_api_error", "message": str(ge)}
            db.add(comp); db.commit()
        except Exception:
            pass
        raise
    except Exception as e:
        try:
            comp = crud.update_comprovante_status(db, comprovante_id, "erro")
            comp.meta = {"error": "processing_failed", "message": str(e)}
            db.add(comp); db.commit()
        except Exception:
            pass
        raise
    finally:
        try:
            if tmp_file and os.path.exists(tmp_file):
                os.remove(tmp_file)
        except Exception:
            pass
        try:
            db.close()
        except Exception:
            pass
