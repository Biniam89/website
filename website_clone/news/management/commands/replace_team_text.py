from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from news.models import NewsArticle

class Command(BaseCommand):
    help = "Search and replace text in NewsArticle title and content fields.\n
    Use --apply to perform changes; otherwise runs as a dry-run that reports matches.\n    Example: python manage.py replace_team_text --old='Manchester United' --new='Manchester City' --apply\n    "

    def add_arguments(self, parser):
        parser.add_argument('--old', required=True, help='Text to replace')
        parser.add_argument('--new', required=True, help='Replacement text')
        parser.add_argument('--apply', action='store_true', help='Apply the changes (writes to DB)')

    def handle(self, *args, **options):
        old = options['old']
        new = options['new']
        apply_changes = options['apply']

        qs = NewsArticle.objects.all()
        total_matches = 0
        updates = []

        for a in qs:
            title_count = a.title.count(old) if a.title else 0
            content_count = a.content.count(old) if a.content else 0
            if title_count or content_count:
                total_matches += title_count + content_count
                updates.append((a, title_count, content_count))

        if not updates:
            self.stdout.write(self.style.SUCCESS('No occurrences of "%s" found in NewsArticle records.' % old))
            return

        self.stdout.write('Found %d total occurrences in %d articles.' % (total_matches, len(updates)))
        for a, tcount, ccount in updates:
            self.stdout.write('- ID %d: title matches=%d, content matches=%d' % (a.pk, tcount, ccount))

        if not apply_changes:
            self.stdout.write(self.style.WARNING('\nDry-run complete. No database changes applied. Re-run with --apply to make replacements.'))
            return

        # apply changes inside transaction
        with transaction.atomic():
            changed = 0
            for a, _, _ in updates:
                new_title = a.title.replace(old, new) if a.title and old in a.title else a.title
                new_content = a.content.replace(old, new) if a.content and old in a.content else a.content
                if new_title != a.title or new_content != a.content:
                    a.title = new_title
                    a.content = new_content
                    a.save(update_fields=['title', 'content'])
                    changed += 1

        self.stdout.write(self.style.SUCCESS('Replaced text in %d articles.' % changed))
