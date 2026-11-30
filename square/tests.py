from django.test import TestCase
from django.urls import reverse


class DateValidationTests(TestCase):
    def test_get_request_shows_placeholders(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, "<option value=\"\" disabled selected>DD</option>", html=True)
        self.assertContains(response, "<option value=\"\" disabled selected>MM</option>", html=True)
        self.assertContains(response, "<option value=\"\" disabled selected>CC</option>", html=True)
        self.assertContains(response, "<option value=\"\" disabled selected>YY</option>", html=True)

    def test_rejects_31_february(self):
        response = self.client.post(reverse("home"), {
            "DD": "31",
            "MM": "2",
            "CC": "20",
            "YY": "24",
        })

        self.assertFalse(response.context["is_click"])
        self.assertIn("Invalid date", response.context["error"])

    def test_accepts_leap_day(self):
        response = self.client.post(reverse("home"), {
            "DD": "29",
            "MM": "2",
            "CC": "20",
            "YY": "24",
        })

        self.assertTrue(response.context["is_click"])
        self.assertIsNone(response.context["error"])
