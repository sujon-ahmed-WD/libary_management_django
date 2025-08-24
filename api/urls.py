from rest_framework.routers import DefaultRouter
from libary.views import Book_View_set,BookBorrowView,BookReturnView

router=DefaultRouter()
router.register('books',Book_View_set)
router.register('borrow',BookBorrowView,basename='borrow')
router.register('return_book_date',BookReturnView,basename='return')
urlpatterns = router.urls
