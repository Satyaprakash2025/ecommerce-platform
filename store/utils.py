from decimal import Decimal
from .models import Product

SESSION_KEY = 'cart'

class SessionCart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(SESSION_KEY)
        if not cart:
            cart = self.session[SESSION_KEY] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        pid = str(product.id)
        if pid not in self.cart:
            self.cart[pid] = {'quantity': 0, 'price': str(product.price)}
        if override_quantity:
            self.cart[pid]['quantity'] = quantity
        else:
            self.cart[pid]['quantity'] += quantity
        self.save()

    def remove(self, product):
        pid = str(product.id)
        if pid in self.cart:
            del self.cart[pid]
            self.save()

    def save(self):
        self.session[SESSION_KEY] = self.cart
        self.session.modified = True

    def clear(self):
        self.session[SESSION_KEY] = {}
        self.session.modified = True

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        products_map = {str(p.id): p for p in products}
        for pid, item in list(self.cart.items()):
            product = products_map.get(pid)
            if product is None:
                continue
            yield {
                'product': product,
                'quantity': item['quantity'],
                'price': Decimal(item['price']),
                'total_price': Decimal(item['price']) * item['quantity']
            }

    def get_total_price(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())
    def update(self, product, quantity):
        """Update quantity of a product in cart"""
        pid = str(product.id)
        if pid in self.cart:
            if quantity > 0:
                self.cart[pid]['quantity'] = quantity
            else:
                del self.cart[pid]   # remove if 0
            self.save()
