from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import GuestbookEntry
from .posts import POSTS


class BlogPageTests(TestCase):
    def test_pages_use_shared_layout(self):
        for page in ("home", "about", "guestbook"):
            with self.subTest(page=page):
                response = self.client.get(reverse(f"blog:{page}"))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, f"blog/{page}.html")
                self.assertTemplateUsed(response, "blog/base.html")

    def test_home_links_to_each_post(self):
        home = self.client.get(reverse("blog:home"))
        for slug, post in POSTS.items():
            with self.subTest(slug=slug):
                url = reverse("blog:post_detail", args=[slug])
                self.assertContains(home, url)
                response = self.client.get(url)
                self.assertContains(response, post["title"])
                self.assertTemplateUsed(response, "blog/post_detail.html")
                self.assertTemplateUsed(response, "blog/base.html")
        self.assertEqual(self.client.get("/posts/unknown-post/").status_code, 404)


class GuestbookTests(TestCase):
    def setUp(self):
        self.url = reverse("blog:guestbook")
        self.data = {
            "full_name": "Читатель Иван Иванович",
            "email": "reader@example.org",
            "text": "Запомнился узор теней на ступенях.",
        }

    def test_required_fields_and_email(self):
        for field, value in [("full_name", ""), ("email", ""), ("email", "ошибка"), ("text", "  ")]:
            with self.subTest(field=field, value=value):
                response = self.client.post(self.url, {**self.data, field: value})
                self.assertIn(field, response.context["form"].errors)
                self.assertFalse(GuestbookEntry.objects.exists())

    def test_publication_and_withdrawal(self):
        response = self.client.post(self.url, {**self.data, "approved": "on"}, follow=True)
        self.assertRedirects(response, self.url)
        self.assertContains(response, "Ваш отзыв отправлен на проверку.")
        self.assertNotContains(response, self.data["text"])
        entry = GuestbookEntry.objects.get()
        self.assertFalse(entry.approved)

        admin = get_user_model().objects.create_superuser(username="moderator")
        self.client.force_login(admin)
        change_url = reverse("admin:blog_guestbookentry_change", args=[entry.pk])
        self.assertContains(self.client.get(change_url), "Проверено")
        self.client.post(change_url, {**self.data, "approved": "on", "_save": "1"})
        self.client.logout()
        published = self.client.get(self.url)
        self.assertContains(published, self.data["full_name"])
        self.assertContains(published, self.data["text"])
        self.assertNotContains(published, self.data["email"])

        self.client.force_login(admin)
        self.client.post(change_url, {**self.data, "_save": "1"})
        self.client.logout()
        self.assertNotContains(self.client.get(self.url), self.data["text"])

