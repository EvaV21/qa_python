import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')

        assert len(collector.books_genre) == 2

    def test_add_new_book_name_more_40_symbols_not_added(self, collector):
        long_name = 'А' * 41

        collector.add_new_book(long_name)

        assert len(collector.books_genre) == 0

    def test_set_book_genre_success(self, collector):
        collector.books_genre['Оно'] = ''

        collector.set_book_genre('Оно', 'Ужасы')

        assert collector.books_genre['Оно'] == 'Ужасы'

    def test_get_book_genre(self, collector):
        collector.books_genre['Оно'] = 'Ужасы'

        result = collector.get_book_genre('Оно')

        assert result == 'Ужасы'

    def test_get_books_genre(self, collector):
        collector.books_genre = {
            'Оно': 'Ужасы',
            'Дюна': 'Фантастика'
        }

        result = collector.get_books_genre()

        assert result == {
            'Оно': 'Ужасы',
            'Дюна': 'Фантастика'
         }

    def test_get_books_with_specific_genre(self, collector):
        collector.books_genre = {
            'Книга 1': 'Фантастика',
            'Книга 2': 'Ужасы'
        }

        result = collector.get_books_with_specific_genre('Фантастика')

        assert result == ['Книга 1']

    def test_get_books_for_children(self, collector):
        collector.books_genre = {
            'Детская': 'Комедии',
            'Страшная': 'Ужасы'
        }

        result = collector.get_books_for_children()

        assert result == ['Детская']

    def test_add_book_in_favorites(self, collector):
        collector.books_genre['Оно'] = ''

        collector.add_book_in_favorites('Оно')

        assert collector.favorites == ['Оно']

    def test_get_list_of_favorites_books(self, collector):
        collector.favorites = ['Оно', 'Дюна']

        result = collector.get_list_of_favorites_books()

        assert result == ['Оно', 'Дюна']

    def test_delete_book_from_favorites(self, collector):
        collector.favorites = ['Оно']

        collector.delete_book_from_favorites('Оно')

        assert collector.favorites == []

    @pytest.mark.parametrize(
        'book_name',
        [
            'Книга',
            'Очень интересная книга',
            'Python для всех'
        ]
    )
    def test_add_new_book_parametrized(self, collector, book_name):
        collector.add_new_book(book_name)

        assert book_name in collector.books_genre
