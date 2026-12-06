from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib.contenttypes.models import ContentType
from .models import Department, Employee, Skill, Attachment


def generic_demo_view(request):
    dept = Department.objects.get_or_create(name="IT Department")
    skill = Skill.objects.get_or_create(name="Python")
    emp, created = Employee.objects.get_or_create(name="NIA",defaults={"department": dept} if hasattr(Employee, "department") else {})
    if hasattr(emp, "skills"):
        emp.skills.add(skill)

    employee_ct = ContentType.objects.get_for_model(Employee)
    department_ct = ContentType.objects.get_for_model(Department)

    att_emp = Attachment.objects.get_or_create(url="https://nia_kapanadze.pdf", content_type=employee_ct, object_id=emp.id,)

    att_dept= Attachment.objects.get_or_create(url="https://example.com/it_rules.pdf",
        content_type=department_ct,
        object_id=dept.id,
    )

    # 4. ყველა Attachment-ის წამოღება, რომელიც Employee-ს ეკუთვნის
    emp_attachments = Attachment.objects.filter(content_type=employee_ct)

    # 5. წინა ქმედების SQL Query
    sql_query = str(emp_attachments.query)

    # 6. Attachment-ის მეშვეობით დაკავშირებული ობიექტის წამოღება (content_object)
    first_emp_att = emp_attachments.first()
    first_dept_att = Attachment.objects.filter(content_type=department_ct).first()

    data = {
        "employee_attachments": [a.url for a in emp_attachments],
        "sql_query": sql_query,
        "from_attachment_to_employee": str(first_emp_att.content_object) if first_emp_att else None,
        "from_attachment_to_department": str(first_dept_att.content_object) if first_dept_att else None,
    }

    return JsonResponse(data)
