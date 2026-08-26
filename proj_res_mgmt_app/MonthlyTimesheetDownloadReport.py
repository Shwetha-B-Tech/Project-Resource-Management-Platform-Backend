from datetime import datetime, date
import calendar
from io import BytesIO
import xlwt
from django.core.mail import EmailMessage
from ts_temp.models import TimesheetDownloadLog

def send_timesheet_download_history():
    today = datetime.now().date()
    if today.month == 1:
        month = 12
        year = today.year - 1
    else:
        month = today.month - 1
        year = today.year
    start_date = date(year, month, 1)
    end_day = calendar.monthrange(year, month)[1]
    end_date = date(year, month, end_day)
    logs = TimesheetDownloadLog.objects.filter(date_created__date__gte=start_date, date_created__date__lte=end_date).order_by('-date_created')
    excelfile = BytesIO()
    wb = xlwt.Workbook(encoding='utf-8')
    history_sheet = wb.add_sheet('TimesheetDownloadHistory')
    history_sheet.write(0, 0, 'Employee/User Name')
    history_sheet.write(0, 1, 'Role')
    history_sheet.write(0, 2, 'Department / Business Unit')
    history_sheet.write(0, 3, 'Date Range (From – To)')
    history_sheet.write(0, 4, 'Duration (Days)')
    history_sheet.write(0, 5, 'Reason for Download')
    history_sheet.write(0, 6, 'Downloaded Date & Time')
    for i, log in enumerate(logs):
        employee_name = ''
        role = ''
        business_unit = ''
        if log.created_by:
            employee_name = (f'{log.created_by.first_name} 'f'{log.created_by.last_name}').strip()
            role = str(log.created_by.role_id.name)
            business_unit = str(log.created_by.company.name)

        date_range = ''
        duration = ''
        if log.start_date and log.end_date:
            date_range = f'{log.start_date} - {log.end_date}'
            total_days = (log.end_date - log.start_date).days + 1
            duration = str(total_days)
        downloaded_datetime = ''
        if log.date_created:
            downloaded_datetime = log.date_created.strftime('%d-%m-%Y %H:%M:%S')
        history_sheet.write(i + 1, 0, employee_name)
        history_sheet.write(i + 1, 1, role)
        history_sheet.write(i + 1, 2, business_unit)
        history_sheet.write(i + 1, 3, date_range)
        history_sheet.write(i + 1, 4, duration)
        history_sheet.write(i + 1, 5, log.reason or '')
        history_sheet.write(i + 1, 6, downloaded_datetime)
    wb.save(excelfile)
    excelfile.seek(0)
    subject = 'Timesheet Download History Report'
    html_body = f'''<!DOCTYPE html><html lang="en">
    <head><style>.div{{margin-top:10px;}}</style></head>
    <body>
    <div class="header">
    <div class="div">
    <p>
    Hi,<br><br>
    Please find attached the Timesheet Download History report for the period from {start_date} to {end_date}.<br><br>
    Happy PaRaMing!
    </p>
    </div>
    </div>
    </body>
    </html>'''

    msg = EmailMessage(
        subject,
        html_body,
        "noreply@bbparam.com",
        ["shweetha.basavaraja@balfourbeatty.com"]
    )

    msg.attach(f'Timesheet_Download_History_{start_date}_to_{end_date}.xls', excelfile.read(),'application/vnd.ms-excel')
    msg.content_subtype = "html"
    msg.send()
    return None
