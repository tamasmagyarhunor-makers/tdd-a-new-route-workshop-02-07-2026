DROP TABLE IF EXISTS toys;
DROP SEQUENCE IF EXISTS toys_id_seq;

-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS toys_id_seq;
CREATE TABLE toys (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    colour VARCHAR(255)
);

INSERT INTO toys (name, colour) VALUES 
 ('Teddy', 'brown'),
 ('ball', 'pink'),
 ('Barbie', 'white');