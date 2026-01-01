import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Импорт данных из CSV файла в базу данных'

    def add_arguments(self, parser):
        parser.add_argument(
            'csv_file',
            type=str,
            help='Путь к CSV файлу с данными о телефонах'
        )

    def handle(self, *args, **options):
        csv_file_path = options['csv_file']

        with open(csv_file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')

            phones_count = 0
            for row in reader:
                try:
                    phone = Phone(
                        id=int(row['id']),
                        name=row['name'],
                        price=int(row['price']),
                        image=row['image'],
                        release_date=datetime.strptime(
                            row['release_date'],
                            '%Y-%m-%d'
                        ).date(),
                        lte_exists=row['lte_exists'].lower() == 'true',
                        slug=slugify(row['name'])
                    )

                    phone.save()
                    phones_count += 1

                    self.stdout.write(
                        self.style.SUCCESS(
                            f'✅ Добавлен: {phone.name} ({phone.price} руб.)'
                        )
                    )

                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(
                            f'❌ Ошибка при импорте {row.get("name", "unknown")}: {e}'
                        )
                    )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n🎉 Импорт завершен! Добавлено телефонов: {phones_count}'
            )
        )

