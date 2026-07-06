from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.core.exceptions import ValidationError
import markdown2
from . import util
import random
class createform(forms.Form):
    title = forms.CharField(label="Title")
    entry = forms.CharField(label="Entry")

def index(request):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    return render(request, "encyclopedia/index.html", {
        "entries": entries
    })

def entry(request, entry):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    if entry.lower() in entries_lower:
        return render(request, "encyclopedia/entry.html", {
            "entry_md": markdown2.markdown(util.get_entry(entry)),
            "entry_name": entry
        })
    else:
        return render(request, "encyclopedia/invalidentry.html")

def newpage(request):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    if request.method == "POST":
        form = createform(request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            if title.lower() not in entries_lower:
                entry = form.cleaned_data["entry"]
                util.save_entry(title, entry)
                return HttpResponseRedirect(reverse("entry", args=[title]))
            elif title.lower() in entries_lower:
                raise ValidationError("Entry name already exists.", "EntryNamingError")
    return render(request, "encyclopedia/newpage.html", {
        "form": createform()
    })