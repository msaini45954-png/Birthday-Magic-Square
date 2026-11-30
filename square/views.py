import calendar

from django.shortcuts import render


def home(request):
    context = {
        "is_click": False,
        "sq_list": None,
        "magic_constant": None,
        "dd_options": range(1, 32),
        "mm_options": range(1, 13),
        "cc_options": range(15, 31),
        "yy_options": range(0, 100),
        "selected_dd": None,
        "selected_mm": None,
        "selected_cc": None,
        "selected_yy": None,
        "error": None,
    }

    if request.method == "POST":
        try:
            dd = int(request.POST.get("DD", 0))
            mm = int(request.POST.get("MM", 0))
            cc = int(request.POST.get("CC", 0))
            yy = int(request.POST.get("YY", 0))
        except (TypeError, ValueError):
            context["error"] = "Please select valid date values."
            return render(request, "base.html", context)

        context["selected_dd"] = dd
        context["selected_mm"] = mm
        context["selected_cc"] = cc
        context["selected_yy"] = yy

        if dd not in range(1, 32) or mm not in range(1, 13):
            context["error"] = "Please select a valid day and month."
            return render(request, "base.html", context)

        if cc not in range(15, 31) or yy not in range(0, 100):
            context["error"] = "Please select valid century and year values."
            return render(request, "base.html", context)

        year = cc * 100 + yy
        last_day = calendar.monthrange(year, mm)[1]

        if dd > last_day:
            context["error"] = f"Invalid date: {dd}/{mm}/{year} does not exist."
            return render(request, "base.html", context)

        # Magic sum or Magic Constant
        total_sum = dd + mm + cc + yy

        # Magic square
        square = [
            [dd, mm, cc, yy],
            [yy + 1, cc - 1, mm - 3, dd + 3],
            [mm - 2, dd + 2, yy + 2, cc - 2],
            [cc + 1, yy - 1, dd + 1, mm - 1],
        ]

        context["sq_list"] = square
        context["is_click"] = True
        context["magic_constant"] = total_sum

    return render(request, "base.html", context)
