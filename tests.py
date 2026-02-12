import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_name_more_40_symbols_not_added(self):
        collector = BooksCollector()

        long_name = 'А' * 41
        collector.add_new_book(long_name)

        assert len(collector.get_books_genre()) == 0

    def test_set_book_genre_success(self):
        collector = BooksCollector()

        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')

        assert collector.get_book_genre('Оно') == 'Ужасы'

    def test_set_book_genre_not_in_genre_list(self):
        collector = BooksCollector()

        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Роман')

        assert collector.get_book_genre('Оно') == ''

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')

        collector.set_book_genre('Книга 1', 'Фантастика')
        collector.set_book_genre('Книга 2', 'Ужасы')

        result = collector.get_books_with_specific_genre('Фантастика')

        assert result == ['Книга 1']

    def test_get_books_for_children(self):
        collector = BooksCollector()

        collector.add_new_book('Книга детям')
        collector.add_new_book('Страшная книга')

        collector.set_book_genre('Книга детям', 'Комедии')
        collector.set_book_genre('Страшная книга', 'Ужасы')

        result = collector.get_books_for_children()

        assert result == ['Книга детям']

    def test_add_book_in_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно')

        assert collector.get_list_of_favorites_books() == ['Оно']

    def test_add_book_in_favorites_twice_not_added(self):
        collector = BooksCollector()

        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно')
        collector.add_book_in_favorites('Оно')

        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно')
        collector.delete_book_from_favorites('Оно')

        assert collector.get_list_of_favorites_books() == []

    @pytest.mark.parametrize(
        'book_name',
        [
            'Книга 1',
            'Очень интересная книга',
            'Python для начинающих'
        ]
    )
    def test_add_new_book_parametrized(self, book_name):
        collector = BooksCollector()

        collector.add_new_book(book_name)

        assert book_name in collector.get_books_genre()
