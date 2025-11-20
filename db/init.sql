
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
('Classical'),
('Hip-Hop'),
('Electronic'),
('Reggae'),
('Metal');
