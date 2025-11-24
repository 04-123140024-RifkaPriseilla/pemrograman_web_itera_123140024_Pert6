def includeme(config):
    # gunakan request_method di route
    config.add_route('get_all', '/api/matakuliah', request_method='GET')
    config.add_route('create', '/api/matakuliah', request_method='POST')
    config.add_route('get_one', '/api/matakuliah/{id}', request_method='GET')
    config.add_route('update', '/api/matakuliah/{id}', request_method='PUT')
    config.add_route('delete', '/api/matakuliah/{id}', request_method='DELETE')
