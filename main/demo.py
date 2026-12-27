from django.http import HttpResponseForbidden


def context(request):
    return {'public_demo': True}


class PublicDemoMiddleware:
    """The public demo never accepts credentials or writes catalog records."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin/') or request.path.rstrip('/') in ('/login', '/logout', '/manage', '/add'):
            return HttpResponseForbidden('Публичное демо: управление каталогом и вход недоступны.')
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        name = request.resolver_match.url_name or ''
        if name.startswith('create_') or name.endswith(('-update', '-delete')):
            return HttpResponseForbidden('Публичное демо: изменение каталога недоступно.')
        return None
