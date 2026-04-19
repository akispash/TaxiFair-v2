from sqlalchemy import Float, String, Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Route(Base):
    __tablename__ = "routes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150))

    # New model fields (preferred)
    morning_time: Mapped[str | None] = mapped_column(String(10), nullable=True)
    afternoon_time: Mapped[str | None] = mapped_column(String(10), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    estimated_revenue: Mapped[float | None] = mapped_column(Float, nullable=True, default=0.0)

    # Backwards-compatible / legacy fields
    day_of_week: Mapped[str | None] = mapped_column(String(20), nullable=True)
    departure_time: Mapped[str | None] = mapped_column(String(10), nullable=True)
    vehicle_id: Mapped[int | None] = mapped_column(ForeignKey("vehicles.id"), nullable=True)
    vehicle = relationship("Vehicle")
