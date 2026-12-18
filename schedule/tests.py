from django.conf import settings
from django.test import TestCase
from django.urls import reverse


class ScheduleViewTests(TestCase):
    def test_allowed_hosts_permits_all_hosts(self):
        self.assertIn('*', settings.ALLOWED_HOSTS)
        response = self.client.get(reverse('schedule'), HTTP_HOST='custom-host.example')
        self.assertEqual(response.status_code, 200)

    def test_schedule_page_renders_bootstrap_table(self):
        response = self.client.get(reverse('schedule'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'bootstrap@5.3.3')
        self.assertContains(response, 'table-responsive')
        self.assertContains(response, 'Weekly Student Slot Schedule')
        self.assertContains(response, 'All Rights Reserved.')
