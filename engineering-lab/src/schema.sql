CREATE TABLE orders (
  id BIGINT PRIMARY KEY,
  due BIGINT NOT NULL CHECK (due > 0),
  currency CHAR(3) NOT NULL,
  state ENUM('open','paid','cancelled') NOT NULL
) ENGINE=InnoDB;

-- One provider, one full capture per order. No split tenders or partial captures.
CREATE TABLE ledger (
  receipt VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
  order_id BIGINT NOT NULL UNIQUE,
  amount BIGINT NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id)
) ENGINE=InnoDB;

CREATE TABLE outbox (
  order_id BIGINT PRIMARY KEY,
  kind VARCHAR(16) NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id)
) ENGINE=InnoDB;

CREATE TABLE review (
  order_id BIGINT NOT NULL,
  receipt VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  reason VARCHAR(32) NOT NULL,
  PRIMARY KEY (order_id, receipt, reason),
  FOREIGN KEY (order_id) REFERENCES orders(id)
) ENGINE=InnoDB;

CREATE TABLE product (
  id INT PRIMARY KEY,
  category INT NOT NULL,
  label VARCHAR(50) NOT NULL,
  INDEX by_label (label)
) ENGINE=InnoDB;
