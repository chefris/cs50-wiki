from django.shortcuts import render
import markdown2
from . import util
import random

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, entry):
    entries = util.list_entries()
    entries_lower = [item.lower() for item in entries]
    if entry.lower() in entries_lower:
        return render(request, "encyclopedia/entry.html", {
            "entry_md": markdown2.markdown(util.get_entry(entry))
        })
    else:
        return render(request, "encyclopedia/invalidentry.html")