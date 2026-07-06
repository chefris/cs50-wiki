from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.core.exceptions import ValidationError
import markdown2
from . import util
import random
# i probably should have put these in functions
class createform(forms.Form):
    title = forms.CharField(label="Title")
    entry = forms.CharField(label="Entry")
class createform2(forms.Form):
    content = forms.CharField(label="Entry")
class createform3(forms.Form): 
    q = forms.CharField(label="search")

def index(request):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    if request.method == "GET":
        form = createform3(request.GET)
        if form.is_valid():
            query = form.cleaned_data
            return HttpResponseRedirect(reverse("search", args=[query["q"]]))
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
        return render(request, "encyclopedia/invalid.html")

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

def search(request, query):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    foundentries = []
    if query.lower() in entries_lower:
        return HttpResponseRedirect(reverse("entry", args=[query]))
    for entry in entries_lower:
        if entry.find(query) != -1:
            foundentries.append(entry)
            print(foundentries)
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "foundentries": foundentries
    })

def edit(request, entryname):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    if entryname.lower() not in entries_lower:
        return render(request, "encyclopedia/invalid.html")
    if request.method == "POST":
        form = createform2(request.POST)
        if form.is_valid():
            content = form.cleaned_data
            util.save_entry(entryname, content["content"])
            return HttpResponseRedirect(reverse("entry", args=[entryname]))
    return render(request, "encyclopedia/edit.html", {
        "entryname": entryname,
        "entrycontent": util.get_entry(entryname)
    })