
from database import db

class Artist(db.Model):
    __tablename__ = "artists"
    ArtistId = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Name = db.Column(db.String(120), nullable=False)

    albums = db.relationship("Album", backref="artist", lazy=True)

class Album(db.Model):
    __tablename__ = "albums"
    AlbumId = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Title = db.Column(db.String(160), nullable=False)
    ArtistId = db.Column(db.Integer, db.ForeignKey("artists.ArtistId"), nullable=False)

    tracks = db.relationship("Track", backref="album", lazy=True)

class Genre(db.Model):
    __tablename__ = "genres"
    GenreId = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Name = db.Column(db.String(120), nullable=False)

    tracks = db.relationship("Track", backref="genre", lazy=True)

class Track(db.Model):
    __tablename__ = "tracks"
    TrackId = db.Column(db.Integer, primary_key=True, autoincrement=True)
    Name = db.Column(db.String(200), nullable=False)
    AlbumId = db.Column(db.Integer, db.ForeignKey("albums.AlbumId"), nullable=False)
    GenreId = db.Column(db.Integer, db.ForeignKey("genres.GenreId"), nullable=False)
    Milliseconds = db.Column(db.Integer, nullable=False)
    UnitPrice = db.Column(db.Float, nullable=False)
