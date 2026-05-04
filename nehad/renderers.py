from rest_framework.renderers import JSONRenderer


class StandardJSONRenderer(JSONRenderer):
    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = renderer_context.get('response') if renderer_context else None
        status_code = response.status_code if response else 200
        is_error = status_code >= 400

        wrapped = {
            'code': status_code,
            'message': data.get('detail', 'error') if is_error and isinstance(data, dict) else 'success',
            'data': None if is_error else data,
        }

        return super().render(wrapped, accepted_media_type, renderer_context)
