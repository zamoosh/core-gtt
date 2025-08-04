from django.db import models
from base_model import BaseModel


class Broker(BaseModel):
    old_id = models.CharField(max_length=24, null=True)
    img = models.URLField(null=True)
    slug = models.SlugField()
    name_en = models.CharField(max_length=256)
    name_fa = models.CharField(max_length=256, null=True)
    logo_url = models.URLField(null=True)
    website_url = models.URLField(null=True)
    published_at = models.DateTimeField(null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["slug"], name="broker_slug_unique"),
        ]
        indexes = [
            models.Index(fields=["deleted_at", "name_en"]),
        ]


class Platform(BaseModel):
    name_en = models.CharField(max_length=256)
    name_fa = models.CharField(max_length=256, null=True)

    class Meta:
        indexes = [
            models.Index(fields=["deleted_at", "name_en"]),
        ]


class Account(BaseModel):
    old_id = models.CharField(max_length=24, null=True)
    broker_old_id = models.CharField(max_length=24, null=True)

    platform = models.ManyToManyField("Platform")
    broker = models.ForeignKey(Broker, on_delete=models.DO_NOTHING)

    name_en = models.CharField(max_length=255)

    spread_type = models.CharField(max_length=255, null=True)
    name_fa = models.CharField(max_length=255, null=True)
    max_open_orders_count = models.CharField(max_length=255, null=True)
    order_execution_type = models.CharField(max_length=255, null=True)

    has_swap_free = models.BooleanField(null=True)
    has_requote = models.BooleanField(null=True)
    has_scalping = models.BooleanField(null=True)
    has_expert_trade_allowed = models.BooleanField(null=True)
    has_stop_level_guarantee = models.BooleanField(null=True)
    has_news_trade = models.BooleanField(null=True)

    min_deposit = models.IntegerField(null=True)
    level_margin_call = models.IntegerField(null=True)
    symbols_count = models.IntegerField(null=True)
    stop_out = models.IntegerField(null=True)

    stop_level = models.FloatField(null=True)
    min_lot_size = models.FloatField(null=True)
    inactivity_fee = models.FloatField(null=True)
    max_deposit = models.FloatField(null=True)
    leverage = models.FloatField(null=True)

    published_at = models.DateTimeField(null=True)


class AccountMeta(BaseModel):
    account = models.OneToOneField(Account, on_delete=models.CASCADE)

    min_deposit = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    max_deposit = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    inactive_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    stop_out = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    has_swap_free = models.BooleanField(default=False)
    expert_trade_allowed = models.BooleanField(default=False)
    has_news_trade = models.BooleanField(default=False)
    max_open_order_count = models.PositiveIntegerField(default=0)
    order_execution_type = models.CharField(max_length=256, null=True)
    average_spread = models.FloatField(null=True)
    has_requote = models.BooleanField(default=False)
    symbols_count = models.PositiveIntegerField(null=True)
    stop_level = models.IntegerField(null=True)
    spread_type = models.CharField(max_length=256, null=True)
    level_margin_call = models.IntegerField(null=True)
    min_lot_size = models.FloatField(null=True)
