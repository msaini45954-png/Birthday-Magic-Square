from django.shortcuts import render


def home(request):
    context = {"is_click": False, "sq_list": None, "magic_constant": None}

    if request.method == "POST":
        dd = int(request.POST.get("DD", 0))
        mm = int(request.POST.get("MM", 0))
        cc = int(request.POST.get("CC", 0))
        yy = int(request.POST.get("YY", 0))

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
