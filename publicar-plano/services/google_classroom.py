# services/google_classroom.py

from .google_api import get_classroom_service


# class GoogleClassroomService:

#     def __init__(self, credentials):
#         self.service = get_classroom_service(credentials)

#     def listar_cursos(self):
#         return self.service.courses().list().execute().get("courses", [])

#     def obter_curso(self, course_id):
#         return self.service.courses().get(
#             id=course_id
#         ).execute()

#     def listar_topicos(self, course_id):
#         return []