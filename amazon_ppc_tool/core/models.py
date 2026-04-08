from __future__ import annotations

from datetime import datetime

from sqlalchemy import Boolean, Date, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Upload(Base):
    __tablename__ = "uploads"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    filename: Mapped[str] = mapped_column(String(255))
    report_type: Mapped[str] = mapped_column(String(64))
    status: Mapped[str] = mapped_column(String(64), default="processed")
    row_count: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class AsinEconomics(Base):
    __tablename__ = "asin_economics"

    asin: Mapped[str] = mapped_column(String(32), primary_key=True)
    sku: Mapped[str | None] = mapped_column(String(64), nullable=True)
    product_title: Mapped[str | None] = mapped_column(String(255), nullable=True)
    selling_price: Mapped[float] = mapped_column(Float, default=0.0)
    landed_cogs: Mapped[float] = mapped_column(Float, default=0.0)
    amazon_fees: Mapped[float] = mapped_column(Float, default=0.0)
    target_margin: Mapped[float] = mapped_column(Float, default=0.0)
    target_acos: Mapped[float] = mapped_column(Float, default=0.3)
    goal_type: Mapped[str] = mapped_column(String(32), default="profit")


class SearchTermPerformance(Base):
    __tablename__ = "search_term_performance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    date: Mapped[datetime | None] = mapped_column(Date, nullable=True)
    campaign_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    ad_group_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    asin: Mapped[str | None] = mapped_column(String(32), nullable=True)
    search_term: Mapped[str] = mapped_column(String(255))
    impressions: Mapped[int] = mapped_column(Integer, default=0)
    clicks: Mapped[int] = mapped_column(Integer, default=0)
    spend: Mapped[float] = mapped_column(Float, default=0.0)
    orders: Mapped[int] = mapped_column(Integer, default=0)
    sales: Mapped[float] = mapped_column(Float, default=0.0)


class CampaignPerformance(Base):
    __tablename__ = "campaign_performance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    date: Mapped[datetime | None] = mapped_column(Date, nullable=True)
    campaign_name: Mapped[str] = mapped_column(String(255))
    impressions: Mapped[int] = mapped_column(Integer, default=0)
    clicks: Mapped[int] = mapped_column(Integer, default=0)
    spend: Mapped[float] = mapped_column(Float, default=0.0)
    orders: Mapped[int] = mapped_column(Integer, default=0)
    sales: Mapped[float] = mapped_column(Float, default=0.0)
    budget: Mapped[float] = mapped_column(Float, default=0.0)


class AdvertisedProductPerformance(Base):
    __tablename__ = "advertised_product_performance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    date: Mapped[datetime | None] = mapped_column(Date, nullable=True)
    campaign_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    asin: Mapped[str] = mapped_column(String(32))
    sku: Mapped[str | None] = mapped_column(String(64), nullable=True)
    impressions: Mapped[int] = mapped_column(Integer, default=0)
    clicks: Mapped[int] = mapped_column(Integer, default=0)
    spend: Mapped[float] = mapped_column(Float, default=0.0)
    orders: Mapped[int] = mapped_column(Integer, default=0)
    sales: Mapped[float] = mapped_column(Float, default=0.0)


class Recommendation(Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    recommendation_type: Mapped[str] = mapped_column(String(64))
    affected_entity: Mapped[str] = mapped_column(String(255))
    data_summary: Mapped[str] = mapped_column(Text)
    why_suggested: Mapped[str] = mapped_column(Text)
    confidence: Mapped[str] = mapped_column(String(32))
    evidence_source: Mapped[str] = mapped_column(String(64))
    suggested_action: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(32), default="Open")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class RecommendationAction(Base):
    __tablename__ = "recommendation_actions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    recommendation_id: Mapped[int] = mapped_column(Integer)
    action: Mapped[str] = mapped_column(String(32))
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    cadence: Mapped[str] = mapped_column(String(16))
    details: Mapped[str] = mapped_column(Text)
    due_date: Mapped[datetime | None] = mapped_column(Date, nullable=True)
    status: Mapped[str] = mapped_column(String(32), default="Open")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Setting(Base):
    __tablename__ = "settings"

    key: Mapped[str] = mapped_column(String(128), primary_key=True)
    value: Mapped[str] = mapped_column(Text)


class ProtectedTerm(Base):
    __tablename__ = "protected_terms"

    term: Mapped[str] = mapped_column(String(128), primary_key=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class NgramMetric(Base):
    __tablename__ = "ngram_metrics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    n: Mapped[int] = mapped_column(Integer)
    ngram: Mapped[str] = mapped_column(String(255))
    asin: Mapped[str | None] = mapped_column(String(32), nullable=True)
    campaign_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    parent_terms: Mapped[int] = mapped_column(Integer, default=0)
    clicks: Mapped[int] = mapped_column(Integer, default=0)
    spend: Mapped[float] = mapped_column(Float, default=0.0)
    orders: Mapped[int] = mapped_column(Integer, default=0)
    sales: Mapped[float] = mapped_column(Float, default=0.0)
    zero_order_parent_terms: Mapped[int] = mapped_column(Integer, default=0)
    label: Mapped[str] = mapped_column(String(16), default="Mixed")
