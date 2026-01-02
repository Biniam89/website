from django.shortcuts import render, get_object_or_404
from .models import NewsArticle, Category
from .forms import ContactForm
from django.shortcuts import redirect
from django.contrib.admin.views.decorators import staff_member_required
from .forms import NewsArticleForm, CategoryForm, CommentForm
from .models import Comment, Contact


# ----- Staff HTML admin panel views (separate from Django admin) -----


@staff_member_required
def staff_dashboard(request):
    counts = {
        'articles': NewsArticle.objects.count(),
        'categories': Category.objects.count(),
        'comments': Comment.objects.count(),
        'contacts': Contact.objects.count(),
    }
    return render(request, 'admin_ui/dashboard.html', {'counts': counts})


@staff_member_required
def staff_list(request, model):
    # model: 'articles' | 'categories' | 'comments' | 'contacts'
    if model == 'articles':
        qs = NewsArticle.objects.all().order_by('-published_at')
        return render(request, 'admin_ui/list.html', {'items': qs, 'model': model, 'title': 'Articles'})
    if model == 'categories':
        qs = Category.objects.all()
        return render(request, 'admin_ui/list.html', {'items': qs, 'model': model, 'title': 'Categories'})
    if model == 'comments':
        qs = Comment.objects.select_related('article').all()
        return render(request, 'admin_ui/list.html', {'items': qs, 'model': model, 'title': 'Comments'})
    if model == 'contacts':
        qs = Contact.objects.all().order_by('-created_at')
        return render(request, 'admin_ui/list.html', {'items': qs, 'model': model, 'title': 'Contacts'})
    return redirect('staff_dashboard')


@staff_member_required
def staff_edit(request, model, pk=None):
    # create or edit
    instance = None
    if pk:
        if model == 'articles':
            instance = get_object_or_404(NewsArticle, pk=pk)
        if model == 'categories':
            instance = get_object_or_404(Category, pk=pk)
        if model == 'comments':
            instance = get_object_or_404(Comment, pk=pk)
        if model == 'contacts':
            instance = get_object_or_404(Contact, pk=pk)

    if model == 'articles':
        form_class = NewsArticleForm
    elif model == 'categories':
        form_class = CategoryForm
    elif model == 'comments':
        form_class = CommentForm
    else:
        # contacts use ContactForm
        form_class = ContactForm

    if request.method == 'POST':
        form = form_class(request.POST, request.FILES or None, instance=instance)
        if form.is_valid():
            form.save()
            return redirect('staff_list', model=model)
    else:
        form = form_class(instance=instance)

    return render(request, 'admin_ui/form.html', {'form': form, 'model': model, 'instance': instance})


@staff_member_required
def staff_delete(request, model, pk):
    # confirmation then delete
    if model == 'articles':
        obj = get_object_or_404(NewsArticle, pk=pk)
    elif model == 'categories':
        obj = get_object_or_404(Category, pk=pk)
    elif model == 'comments':
        obj = get_object_or_404(Comment, pk=pk)
    else:
        obj = get_object_or_404(Contact, pk=pk)

    if request.method == 'POST':
        obj.delete()
        return redirect('staff_list', model=model)

    return render(request, 'admin_ui/confirm_delete.html', {'obj': obj, 'model': model})

def home(request):
    contact_success = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            contact_success = True
            form = ContactForm()
    else:
        form = ContactForm()

    articles = NewsArticle.objects.all().order_by('-published_at')
    categories = Category.objects.all()

    context = {
        'articles': articles,
        'categories': categories,
        'contact_form': form,
        'contact_success': contact_success,
    }
    return render(request, 'home.html', context)


def detail(request, pk):
    article = get_object_or_404(NewsArticle, pk=pk)

    context = {
        'article': article
    }
    return render(request, 'detail.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            # show a success message in the template
            return render(request, 'contact.html', {'form': ContactForm(), 'success': True})
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})
