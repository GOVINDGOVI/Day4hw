

from django.shortcuts import render

def color_info(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        color = request.POST.get('color')
        
        return render(request, 'result.html', {
            'name':name,
            'color': color,
            'formData': request.POST
            
        })
        
    return render(request, 'index.html')
