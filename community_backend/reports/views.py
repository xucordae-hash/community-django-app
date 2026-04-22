from rest_framework import viewsets
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils import timezone
import json
from .models import Report
from .serializers import ReportSerializer


# ============ API VIEWSET ============
class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all().order_by('-created_at')
    serializer_class = ReportSerializer


# ============ LANGUAGE TRANSLATIONS ============
LANGS = {
    'en': {
        'appName': 'CommUnity',
        'tagline': 'Service Delivery. Your Voice. Your Area.',
        'reportBtn': '⚡ Report a Problem',
        'myArea': 'My Area',
        'stage': 'Stage',
        'nextOutage': 'Next outage',
        'nearbyFaults': 'Nearby Faults',
        'filterAll': 'All',
        'filterElec': 'Electricity',
        'filterWater': 'Water',
        'filterRoad': 'Road',
        'home': 'Home',
        'map': 'Map',
        'myReports': 'My Reports',
        'selectFaultType': 'Select Fault Type',
        'locationAuto': '📍 Location: Auto-detected',
        'addPhoto': '+ Add Photo',
        'submit': 'Submit Report',
        'back': '← Back',
        'reportedAgo': 'ago',
        'inProgress': 'In Progress',
        'submitted': 'Submitted',
        'resolved': 'Resolved',
        'acknowledged': 'Acknowledged',
        'reportFault': 'Report a Fault',
        'descPlaceholder': 'Describe the issue (optional)...',
        'successTitle': 'Report Submitted!',
        'successMsg': 'Your fault report has been received.',
        'viewMyReports': 'View My Reports',
        'backHome': 'Back to Home',
        'myReportsTitle': 'My Reports',
        'noReports': 'No reports yet.',
        'alertBanner': '⚠️ Critical alert: Substation fault reported 0.8km away in Vilakazi St',
        'dismiss': '✕',
    },
    'zu': {
        'appName': 'CommUnity',
        'reportBtn': '⚡ Bika Inkinga',
        'myArea': 'Indawo Yami',
        'stage': 'Izinga',
        'nextOutage': 'Ukuphuma kukagesi okulandelayo',
        'nearbyFaults': 'Amaphutha Aseduze',
        'filterAll': 'Konke',
        'filterElec': 'Ugesi',
        'filterWater': 'Amanzi',
        'filterRoad': 'Umgwaqo',
        'home': 'Ikhaya',
        'map': 'Imephu',
        'myReports': 'Imibiko Yami',
        'selectFaultType': 'Khetha Uhlobo Lwephutha',
        'locationAuto': '📍 Indawo: Itholakele',
        'addPhoto': '+ Engeza Isithombe',
        'submit': 'Thumela Umbiko',
        'back': '← Emuva',
        'reportedAgo': 'edlule',
        'inProgress': 'Kuyaqhubeka',
        'submitted': 'Kuthunyeliwe',
        'resolved': 'Kusonjululiwe',
        'acknowledged': 'Kuqashelwe',
        'reportFault': 'Bika Iphutha',
        'descPlaceholder': 'Chaza inkinga (okukhethiwe)...',
        'successTitle': 'Umbiko Uthunyiwe!',
        'successMsg': 'Umbiko wakho wamukeli.',
        'viewMyReports': 'Buka Imibiko Yami',
        'backHome': 'Buyela Ekhaya',
        'myReportsTitle': 'Imibiko Yami',
        'noReports': 'Alikho imibiko.',
        'alertBanner': '⚠️ Isixwayiso: Inkinga yesiteshi sikagesi eVilakazi St',
        'dismiss': '✕',
    },
    'af': {
        'appName': 'CommUnity',
        'reportBtn': '⚡ Rapporteer \'n Probleem',
        'myArea': 'My Area',
        'stage': 'Stadium',
        'nextOutage': 'Volgende onderbreking',
        'nearbyFaults': 'Nabygeleë Foute',
        'filterAll': 'Alles',
        'filterElec': 'Elektrisiteit',
        'filterWater': 'Water',
        'filterRoad': 'Pad',
        'home': 'Tuis',
        'map': 'Kaart',
        'myReports': 'My Verslae',
        'selectFaultType': 'Kies Foutetipe',
        'locationAuto': '📍 Ligging: Auto-bespeur',
        'addPhoto': '+ Voeg Foto By',
        'submit': 'Dien Verslag In',
        'back': '← Terug',
        'reportedAgo': 'gelede',
        'inProgress': 'In Proses',
        'submitted': 'Ingedien',
        'resolved': 'Opgelos',
        'acknowledged': 'Erken',
        'reportFault': 'Rapporteer \'n Fout',
        'descPlaceholder': 'Beskryf die probleem (opsioneel)...',
        'successTitle': 'Verslag Ingedien!',
        'successMsg': 'Jou foutverslag is ontvang.',
        'viewMyReports': 'Sien My Verslae',
        'backHome': 'Terug na Tuis',
        'myReportsTitle': 'My Verslae',
        'noReports': 'Nog geen verslae nie.',
        'alertBanner': '⚠️ Kritieke waarskuwing: Substasiedefek in Vilakazi St',
        'dismiss': '✕',
    },
}


def get_language(request):
    """Get language from session or cookie"""
    lang = request.session.get('language', 'en')
    if lang not in ['en', 'zu', 'af']:
        lang = 'en'
    return lang


# ============ FRONTEND VIEWS ============

def home(request):
    """Home page view"""
    lang_code = get_language(request)
    t = LANGS[lang_code]
    
    # Initial fault data
    faults = [
        {'id': 1, 'type': 'Water', 'icon': '💧', 'title': 'Water leak', 
         'street': 'Main St, Soweto', 'time': '2h', 'status': 'In Progress', 
         'color': '#2196F3'},
        {'id': 2, 'type': 'Road', 'icon': '🚧', 'title': 'Pothole', 
         'street': 'Vilakazi St, Soweto', 'time': '5h', 'status': 'Acknowledged', 
         'color': '#FF9800'},
        {'id': 3, 'type': 'Electricity', 'icon': '⚡', 'title': 'Load Shedding (extended)', 
         'street': 'Khumalo Rd, Tembisa', 'time': '1h', 'status': 'In Progress', 
         'color': '#F44336'},
        {'id': 4, 'type': 'Electricity', 'icon': '⚡', 'title': 'Transformer sparking', 
         'street': 'Dube St, Soweto', 'time': '30m', 'status': 'Submitted', 
         'color': '#F44336'},
        {'id': 5, 'type': 'Water', 'icon': '💧', 'title': 'No water supply', 
         'street': 'Chris Hani Rd', 'time': '3h', 'status': 'Resolved', 
         'color': '#2196F3'},
    ]
    
    context = {
        't': t,
        'lang_code': lang_code,
        'faults': faults,
        'filter': 'All',
        'show_alert': True,
    }
    return render(request, 'home.html', context)


def map_view(request):
    """Map page view"""
    lang_code = get_language(request)
    t = LANGS[lang_code]
    
    context = {
        't': t,
        'lang_code': lang_code,
    }
    return render(request, 'map.html', context)


def my_reports(request):
    """My Reports page view"""
    lang_code = get_language(request)
    t = LANGS[lang_code]
    
    # Get reports from database
    reports = Report.objects.all().order_by('-created_at')
    
    context = {
        't': t,
        'lang_code': lang_code,
        'reports': reports,
    }
    return render(request, 'my_reports.html', context)


def report_fault(request):
    """Report Fault page view"""
    lang_code = get_language(request)
    t = LANGS[lang_code]
    
    context = {
        't': t,
        'lang_code': lang_code,
    }
    return render(request, 'report_fault.html', context)


def submit_report(request):
    """Handle report submission (POST)"""
    if request.method == 'POST':
        report_type = request.POST.get('type')
        description = request.POST.get('description', '')
        location = request.POST.get('location', 'Soweto (auto-detected)')
        
        if report_type:
            Report.objects.create(
                type=report_type,
                description=description,
                location=location,
                status='Submitted'
            )
            return redirect('home')
    
    return redirect('report_fault')


@csrf_exempt
@require_http_methods(["POST"])
def api_submit_report(request):
    """API endpoint for submitting reports (AJAX)"""
    try:
        data = json.loads(request.body)
        report = Report.objects.create(
            type=data.get('type'),
            description=data.get('description', ''),
            location=data.get('location', 'Soweto'),
            status='Submitted'
        )
        return JsonResponse({'success': True, 'id': report.id})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)


def get_faults(request):
    """API endpoint to get faults"""
    faults = Report.objects.all().order_by('-created_at')
    data = []
    
    for fault in faults:
        data.append({
            'id': fault.id,
            'type': fault.type,
            'icon': '⚡' if fault.type == 'Electricity' else '💧' if fault.type == 'Water' else '🚧' if fault.type == 'Road' else '📋',
            'title': fault.type + ' fault',
            'street': fault.location,
            'time': fault.created_at.strftime('%H:%M'),
            'status': fault.status,
            'color': '#F44336' if fault.type == 'Electricity' else '#2196F3' if fault.type == 'Water' else '#FF9800' if fault.type == 'Road' else '#9C27B0',
        })
    
    return JsonResponse(data, safe=False)
