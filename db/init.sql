
DROP DATABASE IF EXISTS inframusic;
CREATE DATABASE inframusic;
USE inframusic;

CREATE TABLE artists (
    ArtistId INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(120) NOT NULL
);

CREATE TABLE albums (
    AlbumId INT AUTO_INCREMENT PRIMARY KEY,
    Title VARCHAR(160) NOT NULL,
    ArtistId INT NOT NULL,
    CONSTRAINT fk_albums_artist FOREIGN KEY (ArtistId) REFERENCES artists(ArtistId)
);

CREATE TABLE genres (
    GenreId INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(120) NOT NULL
);

CREATE TABLE tracks (
    TrackId INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(200) NOT NULL,
    AlbumId INT NOT NULL,
    GenreId INT NOT NULL,
    Milliseconds INT NOT NULL,
    UnitPrice DECIMAL(5,2) NOT NULL,
    CONSTRAINT fk_tracks_album FOREIGN KEY (AlbumId) REFERENCES albums(AlbumId),
    CONSTRAINT fk_tracks_genre FOREIGN KEY (GenreId) REFERENCES genres(GenreId)
);

INSERT INTO genres (Name) VALUES
('Rock'),
('Pop'),
('Jazz'),
('Hip-Hop'),
('Classical'),
('Electronic'),
('R&B');

INSERT INTO artists (Name) VALUES
('Daft Punk'),
('Adele'),
('Drake'),
('Hans Zimmer'),
('Coldplay');

INSERT INTO albums (Title, ArtistId) VALUES
('Random Access Memories', 1),
('25', 2),
('Scorpion', 3),
('Inception OST', 4),
('Parachutes', 5);

INSERT INTO tracks (Name, AlbumId, GenreId, Milliseconds, UnitPrice) VALUES
('Get Lucky', 1, 1, 240000, 0.99),
('Instant Crush', 1, 1, 310000, 0.99),
('Lose Yourself to Dance', 1, 1, 285000, 0.99),

('Hello', 2, 2, 295000, 1.29),
('Send My Love', 2, 2, 230000, 1.29),

('Hotline Bling', 3, 4, 260000, 1.29),
('God''s Plan', 3, 4, 250000, 1.29),
('Nonstop', 3, 4, 240000, 1.29),

('Time', 4, 5, 280000, 0.99),
('Dream Is Collapsing', 4, 5, 160000, 0.99),

('Yellow', 5, 1, 270000, 0.99),
('Fix You', 5, 1, 300000, 0.99);

