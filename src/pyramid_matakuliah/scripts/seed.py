# script untuk menambahkan data awal
import os
from ..db import get_engine, get_session
from ..models import Base, Matakuliah

def main():
    # allow override via env DATABASE_URL
    db_url = os.environ.get('DATABASE_URL', 'sqlite:///dev.db')
    engine = get_engine({'sqlalchemy.url': db_url})
    # create tables if not exist
    Base.metadata.create_all(engine)
    session = get_session()

    initial = [
        {'kode_mk': 'IF101', 'nama_mk': 'Algoritma dan Pemrograman', 'sks': 3, 'semester': 1},
        {'kode_mk': 'IF102', 'nama_mk': 'Struktur Data', 'sks': 3, 'semester': 2},
        {'kode_mk': 'IF201', 'nama_mk': 'Basis Data', 'sks': 3, 'semester': 3},
    ]
    for it in initial:
        exists = session.query(Matakuliah).filter_by(kode_mk=it['kode_mk']).first()
        if not exists:
            m = Matakuliah(**it)
            session.add(m)
    session.commit()
    print('Seed data added.')

if __name__ == '__main__':
    main()
