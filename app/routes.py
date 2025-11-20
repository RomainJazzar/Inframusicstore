from flask import Blueprint, jsonify, request
from models import Artist, Album, Genre, Track
from database import db

bp = Blueprint("api", __name__, url_prefix="/api")


# ---------- SERIALIZERS ----------

def serialize_artist(artist):
    return {
        "ArtistId": artist.ArtistId,
        "Name": artist.Name,
    }


def serialize_album(album):
    return {
        "AlbumId": album.AlbumId,
        "Title": album.Title,
        "ArtistId": album.ArtistId,
    }


def serialize_genre(genre):
    return {
        "GenreId": genre.GenreId,
        "Name": genre.Name,
    }


def serialize_track(track):
    return {
        "TrackId": track.TrackId,
        "Name": track.Name,
        "AlbumId": track.AlbumId,
        "GenreId": track.GenreId,
        "Milliseconds": track.Milliseconds,
        "UnitPrice": float(track.UnitPrice),
    }


# ============================================================
#                       ARTISTS CRUD
# ============================================================

@bp.get("/artists")
def get_artists():
    artists = Artist.query.all()
    return jsonify([serialize_artist(a) for a in artists]), 200


@bp.get("/artists/<int:artist_id>")
def get_artist(artist_id):
    artist = Artist.query.get(artist_id)
    if not artist:
        return jsonify({"error": "Artist not found"}), 404
    return jsonify(serialize_artist(artist)), 200


@bp.post("/artists")
def create_artist():
    data = request.get_json() or {}
    name = data.get("Name")

    if not name:
        return jsonify({"error": "Name is required"}), 400

    artist = Artist(Name=name)
    db.session.add(artist)
    db.session.commit()

    return jsonify(serialize_artist(artist)), 201


@bp.put("/artists/<int:artist_id>")
def update_artist(artist_id):
    artist = Artist.query.get(artist_id)
    if not artist:
        return jsonify({"error": "Artist not found"}), 404

    data = request.get_json() or {}
    name = data.get("Name")

    if name:
        artist.Name = name

    db.session.commit()
    return jsonify(serialize_artist(artist)), 200


@bp.delete("/artists/<int:artist_id>")
def delete_artist(artist_id):
    artist = Artist.query.get(artist_id)
    if not artist:
        return jsonify({"error": "Artist not found"}), 404

    db.session.delete(artist)
    db.session.commit()
    return jsonify({"message": "Artist deleted"}), 200


# ============================================================
#                       ALBUMS CRUD
# ============================================================

@bp.get("/albums")
def get_albums():
    albums = Album.query.all()
    return jsonify([serialize_album(a) for a in albums]), 200


@bp.get("/albums/<int:album_id>")
def get_album(album_id):
    album = Album.query.get(album_id)
    if not album:
        return jsonify({"error": "Album not found"}), 404
    return jsonify(serialize_album(album)), 200


@bp.post("/albums")
def create_album():
    data = request.get_json() or {}
    title = data.get("Title")
    artist_id = data.get("ArtistId")

    if not title or not artist_id:
        return jsonify({"error": "Title and ArtistId are required"}), 400

    album = Album(Title=title, ArtistId=artist_id)
    db.session.add(album)
    db.session.commit()

    return jsonify(serialize_album(album)), 201


@bp.put("/albums/<int:album_id>")
def update_album(album_id):
    album = Album.query.get(album_id)
    if not album:
        return jsonify({"error": "Album not found"}), 404

    data = request.get_json() or {}
    title = data.get("Title")
    artist_id = data.get("ArtistId")

    if title:
        album.Title = title
    if artist_id:
        album.ArtistId = artist_id

    db.session.commit()
    return jsonify(serialize_album(album)), 200


@bp.delete("/albums/<int:album_id>")
def delete_album(album_id):
    album = Album.query.get(album_id)
    if not album:
        return jsonify({"error": "Album not found"}), 404

    db.session.delete(album)
    db.session.commit()
    return jsonify({"message": "Album deleted"}), 200


# ============================================================
#                       GENRES CRUD
# ============================================================

@bp.get("/genres")
def get_genres():
    genres = Genre.query.all()
    return jsonify([serialize_genre(g) for g in genres]), 200


@bp.get("/genres/<int:genre_id>")
def get_genre(genre_id):
    genre = Genre.query.get(genre_id)
    if not genre:
        return jsonify({"error": "Genre not found"}), 404
    return jsonify(serialize_genre(genre)), 200


@bp.post("/genres")
def create_genre():
    data = request.get_json() or {}
    name = data.get("Name")

    if not name:
        return jsonify({"error": "Name is required"}), 400

    genre = Genre(Name=name)
    db.session.add(genre)
    db.session.commit()

    return jsonify(serialize_genre(genre)), 201


@bp.put("/genres/<int:genre_id>")
def update_genre(genre_id):
    genre = Genre.query.get(genre_id)
    if not genre:
        return jsonify({"error": "Genre not found"}), 404

    data = request.get_json() or {}
    name = data.get("Name")

    if name:
        genre.Name = name

    db.session.commit()
    return jsonify(serialize_genre(genre)), 200


@bp.delete("/genres/<int:genre_id>")
def delete_genre(genre_id):
    genre = Genre.query.get(genre_id)
    if not genre:
        return jsonify({"error": "Genre not found"}), 404

    db.session.delete(genre)
    db.session.commit()
    return jsonify({"message": "Genre deleted"}), 200


# ============================================================
#                       TRACKS CRUD
# ============================================================

@bp.get("/tracks")
def get_tracks():
    tracks = Track.query.all()
    return jsonify([serialize_track(t) for t in tracks]), 200


@bp.get("/tracks/<int:track_id>")
def get_track(track_id):
    track = Track.query.get(track_id)
    if not track:
        return jsonify({"error": "Track not found"}), 404
    return jsonify(serialize_track(track)), 200


@bp.post("/tracks")
def create_track():
    data = request.get_json() or {}

    required_fields = ["Name", "AlbumId", "GenreId", "Milliseconds", "UnitPrice"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        track = Track(
            Name=data["Name"],
            AlbumId=int(data["AlbumId"]),
            GenreId=int(data["GenreId"]),
            Milliseconds=int(data["Milliseconds"]),
            UnitPrice=float(data["UnitPrice"]),
        )
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid data types"}), 400

    db.session.add(track)
    db.session.commit()
    return jsonify(serialize_track(track)), 201


@bp.put("/tracks/<int:track_id>")
def update_track(track_id):
    track = Track.query.get(track_id)
    if not track:
        return jsonify({"error": "Track not found"}), 404

    data = request.get_json() or {}

    # On met à jour seulement les champs fournis
    if "Name" in data:
        track.Name = data["Name"]
    if "AlbumId" in data:
        try:
            track.AlbumId = int(data["AlbumId"])
        except (ValueError, TypeError):
            return jsonify({"error": "AlbumId must be an integer"}), 400
    if "GenreId" in data:
        try:
            track.GenreId = int(data["GenreId"])
        except (ValueError, TypeError):
            return jsonify({"error": "GenreId must be an integer"}), 400
    if "Milliseconds" in data:
        try:
            track.Milliseconds = int(data["Milliseconds"])
        except (ValueError, TypeError):
            return jsonify({"error": "Milliseconds must be an integer"}), 400
    if "UnitPrice" in data:
        try:
            track.UnitPrice = float(data["UnitPrice"])
        except (ValueError, TypeError):
            return jsonify({"error": "UnitPrice must be a number"}), 400

    db.session.commit()
    return jsonify(serialize_track(track)), 200


@bp.delete("/tracks/<int:track_id>")
def delete_track(track_id):
    track = Track.query.get(track_id)
    if not track:
        return jsonify({"error": "Track not found"}), 404

    db.session.delete(track)
    db.session.commit()
    return jsonify({"message": "Track deleted"}), 200
