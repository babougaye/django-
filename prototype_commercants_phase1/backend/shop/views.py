from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, F
from .models import Product, Stock, Sale
from .serializers import ProductSerializer, StockSerializer, SaleSerializer
from django.utils import timezone
from datetime import timedelta
import pandas as pd
from prophet import Prophet

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer

class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.select_related('product').all()
    serializer_class = StockSerializer

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        low = self.get_queryset().filter(quantity__lte=F('threshold'))
        serializer = self.get_serializer(low, many=True)
        return Response(serializer.data)

class SaleViewSet(viewsets.ModelViewSet):
    queryset = Sale.objects.select_related('product').all().order_by('-timestamp')
    serializer_class = SaleSerializer

    @action(detail=False, methods=['get'])
    def sales_summary(self, request):
        since = timezone.now() - timedelta(days=30)
        qs = self.get_queryset().filter(timestamp__gte=since)
        total_sales = qs.aggregate(total_amount=Sum(F('quantity') * F('price')))
        top_products = qs.values('product__name').annotate(total_qty=Sum('quantity')).order_by('-total_qty')[:5]
        return Response({'total_sales': total_sales, 'top_products': list(top_products)})

    @action(detail=False, methods=['get'])
    def forecast(self, request):
        qs = self.get_queryset().order_by('timestamp')
        if not qs.exists():
            return Response({'error': 'Pas de données de ventes pour la prévision'}, status=400)
        data = [{'ds': s.timestamp, 'y': float(s.quantity) * float(s.price)} for s in qs]
        df = pd.DataFrame(data)
        model = Prophet()
        model.fit(df)
        future = model.make_future_dataframe(periods=7)
        forecast = model.predict(future)
        forecast_data = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(7).to_dict(orient='records')
        return Response({'forecast': forecast_data})
