from pyramid.view import view_config
from pyramid.response import Response
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPConflict
from .models import Matakuliah
from .db import get_session
from sqlalchemy.exc import IntegrityError

@view_config(route_name='get_all', renderer='json')
def get_all(request):
    session = get_session()
    items = session.query(Matakuliah).all()
    return {'matakuliahs': [m.to_dict() for m in items]}

@view_config(route_name='get_one', renderer='json')
def get_one(request):
    session = get_session()
    try:
        id_ = int(request.matchdict['id'])
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Invalid id'})
    item = session.get(Matakuliah, id_)
    if not item:
        raise HTTPNotFound(json_body={'error': 'Matakuliah not found'})
    return item.to_dict()

@view_config(route_name='create', renderer='json')
def create(request):
    session = get_session()
    try:
        data = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Request body must be JSON'})

    required = ['kode_mk', 'nama_mk', 'sks', 'semester']
    for f in required:
        if f not in data:
            raise HTTPBadRequest(json_body={'error': f'Missing field: {f}'})

    try:
        m = Matakuliah(
            kode_mk=str(data['kode_mk']).strip(),
            nama_mk=str(data['nama_mk']).strip(),
            sks=int(data['sks']),
            semester=int(data['semester'])
        )
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Invalid field types'})

    session.add(m)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPConflict(json_body={'error': 'kode_mk must be unique'})
    return m.to_dict()

@view_config(route_name='update', renderer='json')
def update(request):
    session = get_session()
    try:
        id_ = int(request.matchdict['id'])
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Invalid id'})
    item = session.get(Matakuliah, id_)
    if not item:
        raise HTTPNotFound(json_body={'error': 'Matakuliah not found'})

    try:
        data = request.json_body
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Request body must be JSON'})

    for field in ('kode_mk', 'nama_mk', 'sks', 'semester'):
        if field in data:
            # basic type casting
            if field in ('sks', 'semester'):
                try:
                    setattr(item, field, int(data[field]))
                except Exception:
                    raise HTTPBadRequest(json_body={'error': f'Invalid value for {field}'})
            else:
                setattr(item, field, str(data[field]).strip())
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPConflict(json_body={'error': 'kode_mk must be unique'})
    return item.to_dict()

@view_config(route_name='delete', renderer='json')
def delete(request):
    session = get_session()
    try:
        id_ = int(request.matchdict['id'])
    except Exception:
        raise HTTPBadRequest(json_body={'error': 'Invalid id'})
    item = session.get(Matakuliah, id_)
    if not item:
        raise HTTPNotFound(json_body={'error': 'Matakuliah not found'})
    session.delete(item)
    session.commit()
    return {'status': 'deleted', 'id': id_}
