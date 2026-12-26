CREATE SCHEMA recordes;
SET search_path TO recordes;
CREATE TABLE recorde (jogador TEXT PRIMARY KEY, pontos INTEGER NOT NULL CHECK (pontos >= 0));
