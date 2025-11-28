-- db/init/seed.sql
-- Usuário demo (sem senha; só para exemplo)
INSERT INTO users (id, email, name, hashed_password, is_active)
VALUES
  (gen_random_uuid(), 'demo@finance.test', 'Usuário Demo', NULL, TRUE)
ON CONFLICT DO NOTHING;

-- Criar uma conta demo
INSERT INTO accounts (id, user_id, name, currency, balance)
SELECT gen_random_uuid(), u.id, 'Conta Pessoal (BRL)', 'BRL', 1000.00
FROM users u
WHERE u.email = 'demo@finance.test'
ON CONFLICT DO NOTHING;

-- Transações demo (crédito e débito)
INSERT INTO transactions (id, account_id, amount, type, description)
SELECT gen_random_uuid(), a.id, 500.00, 'credit', 'Recebimento exemplo'
FROM accounts a JOIN users u ON a.user_id = u.id
WHERE u.email = 'demo@finance.test'
LIMIT 1;

INSERT INTO transactions (id, account_id, amount, type, description)
SELECT gen_random_uuid(), a.id, 120.50, 'debit', 'Compra exemplo'
FROM accounts a JOIN users u ON a.user_id = u.id
WHERE u.email = 'demo@finance.test'
LIMIT 1;

-- Preços de exemplo
INSERT INTO prices (id, asset_symbol, price, source)
VALUES
  (gen_random_uuid(), 'BTC', 60000.00, 'manual'),
  (gen_random_uuid(), 'ETH', 3500.00, 'manual')
ON CONFLICT DO NOTHING;
