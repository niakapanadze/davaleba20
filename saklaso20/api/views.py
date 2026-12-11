from django.contrib.contenttypes.models import ContentType
from .models import Department, Employee, Attachment

employee_ct = ContentType.objects.get_for_model(Employee)
department_ct = ContentType.objects.get_for_model(Department)

emp = Employee.objects.first()
dept = Department.objects.first()

att_emp = Attachment.objects.create(url="https://nia_kapanadze.pdf", content_type=employee_ct, object_id=emp.id)
att_dept = Attachment.objects.create(url="https://example.com/it_rules.pdf", content_type=department_ct, object_id=dept.id)
emp_attachments = Attachment.objects.filter(content_type=employee_ct)

sql_query = str(emp_attachments.query)

first_emp_att = emp_attachments.first()
first_dept_att = Attachment.objects.filter(content_type=department_ct).first()

print(first_emp_att.content_object)
print(first_dept_att.content_object)
print(sql_query)
