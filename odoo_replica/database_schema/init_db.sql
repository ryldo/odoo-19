-- Odoo Replica Database Schema
-- Modules: Contacts, Inventory, Sales, Purchases, Accounting, POS

-- 1. BASE: CONTACTS (res_partner)
CREATE TABLE res_partner (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    complete_name VARCHAR(512),
    is_company BOOLEAN DEFAULT FALSE,
    parent_id INTEGER REFERENCES res_partner(id),
    email VARCHAR(255),
    phone VARCHAR(50),
    street VARCHAR(255),
    city VARCHAR(100),
    zip VARCHAR(20),
    vat VARCHAR(50), -- Tax ID
    property_account_receivable_id INTEGER, -- Accounting link
    property_account_payable_id INTEGER,    -- Accounting link
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. INVENTORY: PRODUCTS (product_template)
CREATE TABLE product_template (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    type VARCHAR(50) DEFAULT 'consu', -- consu, service, product
    categorical_id INTEGER, -- Link to categories
    list_price DECIMAL(19,4) DEFAULT 0.0,
    standard_price DECIMAL(19,4) DEFAULT 0.0, -- Cost
    uom_id INTEGER, -- Unit of Measure
    active BOOLEAN DEFAULT TRUE
);

CREATE TABLE product_product (
    id SERIAL PRIMARY KEY,
    product_tmpl_id INTEGER REFERENCES product_template(id),
    barcode VARCHAR(255),
    default_code VARCHAR(255) -- Internal Reference
);

-- 3. SALES: ORDERS (sale_order)
CREATE TABLE sale_order (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL, -- SO001
    partner_id INTEGER REFERENCES res_partner(id),
    date_order TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    state VARCHAR(20) DEFAULT 'draft', -- draft, sent, sale, done, cancel
    amount_untaxed DECIMAL(19,4) DEFAULT 0.0,
    amount_tax DECIMAL(19,4) DEFAULT 0.0,
    amount_total DECIMAL(19,4) DEFAULT 0.0,
    user_id INTEGER -- Salesperson
);

CREATE TABLE sale_order_line (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES sale_order(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_product(id),
    name TEXT, -- Description
    product_uom_qty DECIMAL(19,4) NOT NULL,
    price_unit DECIMAL(19,4) NOT NULL,
    discount DECIMAL(19,4) DEFAULT 0.0,
    price_subtotal DECIMAL(19,4)
);

-- 4. PURCHASES: ORDERS (purchase_order)
CREATE TABLE purchase_order (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL, -- PO001
    partner_id INTEGER REFERENCES res_partner(id),
    date_order TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    state VARCHAR(20) DEFAULT 'draft', -- draft, sent, purchase, done, cancel
    amount_total DECIMAL(19,4) DEFAULT 0.0
);

CREATE TABLE purchase_order_line (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES purchase_order(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_product(id),
    product_qty DECIMAL(19,4) NOT NULL,
    price_unit DECIMAL(19,4) NOT NULL,
    price_subtotal DECIMAL(19,4)
);

-- 5. STOCK: PICKINGS & MOVES
CREATE TABLE stock_location (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    usage VARCHAR(50) -- internal, customer, inventory, supplier
);

CREATE TABLE stock_picking (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE,
    partner_id INTEGER REFERENCES res_partner(id),
    picking_type VARCHAR(50), -- incoming, outgoing, internal
    location_id INTEGER REFERENCES stock_location(id),
    location_dest_id INTEGER REFERENCES stock_location(id),
    state VARCHAR(20) DEFAULT 'draft',
    origin VARCHAR(255) -- SO001 or PO001
);

CREATE TABLE stock_move (
    id SERIAL PRIMARY KEY,
    picking_id INTEGER REFERENCES stock_picking(id) ON DELETE CASCADE,
    product_id INTEGER REFERENCES product_product(id),
    product_uom_qty DECIMAL(19,4),
    location_id INTEGER REFERENCES stock_location(id),
    location_dest_id INTEGER REFERENCES stock_location(id),
    state VARCHAR(20) DEFAULT 'draft'
);

-- 6. ACCOUNTING: MOVES (Invoices & Journal Entries)
CREATE TABLE account_journal (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    code VARCHAR(10),
    type VARCHAR(20) -- sale, purchase, cash, bank
);

CREATE TABLE account_move (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE, -- INV/2024/0001
    move_type VARCHAR(20), -- out_invoice, in_invoice, entry
    state VARCHAR(20) DEFAULT 'draft',
    date DATE,
    partner_id INTEGER REFERENCES res_partner(id),
    journal_id INTEGER REFERENCES account_journal(id),
    amount_total DECIMAL(19,4) DEFAULT 0.0,
    payment_state VARCHAR(20) DEFAULT 'not_paid'
);

CREATE TABLE account_move_line (
    id SERIAL PRIMARY KEY,
    move_id INTEGER REFERENCES account_move(id) ON DELETE CASCADE,
    name VARCHAR(255),
    account_id INTEGER,
    debit DECIMAL(19,4) DEFAULT 0.0,
    credit DECIMAL(19,4) DEFAULT 0.0,
    product_id INTEGER REFERENCES product_product(id)
);

-- 7. POS: Point of Sale
CREATE TABLE pos_session (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    start_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    stop_at TIMESTAMP,
    state VARCHAR(20) DEFAULT 'opening_control'
);

CREATE TABLE pos_order (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    session_id INTEGER REFERENCES pos_session(id),
    partner_id INTEGER REFERENCES res_partner(id),
    date_order TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    amount_total DECIMAL(19,4)
);
