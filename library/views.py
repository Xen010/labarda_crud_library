from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Book

class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'
    paginate_by = 9  # optional

    def get_queryset(self):
        qs = Book.objects.all()
        q = self.request.GET.get('q')
        sort = self.request.GET.get('sort')
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(author__icontains=q))
        if sort == 'newest':
            qs = qs.order_by('-published_date')
        elif sort == 'oldest':
            qs = qs.order_by('published_date')
        else:
            qs = qs.order_by('-id')
        return qs

class BookDetailView(DetailView):
    model = Book
    template_name = 'library/book_detail.html'

class BookCreateView(CreateView):
    model = Book
    template_name = 'library/book_form.html'
    fields = ['title','author','published_date','isbn','description','cover_image']
    success_url = reverse_lazy('library:book_list')

class BookUpdateView(UpdateView):
    model = Book
    template_name = 'library/book_form.html'
    fields = ['title','author','published_date','isbn','description','cover_image']
    success_url = reverse_lazy('library:book_list')

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('library:book_list')
