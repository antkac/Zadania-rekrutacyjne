from django.shortcuts import render
from django.contrib import messages
from .forms import UploadFileForm, PeselForm
from django.core.files.storage import FileSystemStorage
from .utils import randomize_text, validate_pesel

def home(request):
	return render(request, 'my_app/home.html', {})



def zadanie1(request):
	if request.method == 'POST':
		form = UploadFileForm(request.POST, request.FILES)
		if form.is_valid():
			file = request.FILES['document']
			output = randomize_text(file)
			return render(request, 'my_app/zadanie1.html', {'form': form, 'output': output})
		else:
			form = Document(Form)
	return render(request, 'my_app/zadanie1.html', {})

def zadanie2(request):
	context = {}
	if request.method == "POST":
		form = PeselForm(request.POST or None)
		result = None
		if form.is_valid():
			pesel = form.cleaned_data['pesel']
			try:
				data = validate_pesel(pesel)
			except ValueError as e:
				messages.error(request, str(e))

			else:
				context['result'] = data
		context['form'] = PeselForm()
		return render(request, 'my_app/zadanie2.html', context)

	context['form'] = PeselForm()
	return render(request, 'my_app/zadanie2.html', context)