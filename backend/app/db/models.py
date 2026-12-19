import datetime as dt
from sqlalchemy import Column, String, Text, Integer, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

def utcnow():
    return dt.datetime.now(dt.timezone.utc)

class Project(Base):
    __tablename__ = "projects"
    id = Column(String(64), primary_key=True)
    name = Column(String(200), nullable=False)
    client_name = Column(String(200), nullable=False)
    description = Column(Text, default="")
    currency = Column(String(12), default="USD")
    hourly_rate = Column(Float, default=85.0)
    hours_per_day = Column(Float, default=6.0)
    portal_token = Column(String(128), unique=True, nullable=False)
    created_at = Column(DateTime, default=utcnow)

    documents = relationship("Document", back_populates="project", cascade="all, delete-orphan")
    requirements = relationship("Requirement", back_populates="project", cascade="all, delete-orphan")
    conflicts = relationship("Conflict", back_populates="project", cascade="all, delete-orphan")
    questions = relationship("ClarificationQuestion", back_populates="project", cascade="all, delete-orphan")
    baselines = relationship("ScopeBaseline", back_populates="project", cascade="all, delete-orphan")
    change_requests = relationship("ChangeRequest", back_populates="project", cascade="all, delete-orphan")
    activities = relationship("ProjectActivity", back_populates="project", cascade="all, delete-orphan")

class Document(Base):
    __tablename__ = "documents"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    filename = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    uploaded_at = Column(DateTime, default=utcnow)
    project = relationship("Project", back_populates="documents")

class Requirement(Base):
    __tablename__ = "requirements"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    code = Column(String(32), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, default="")
    status = Column(String(40), default="Confirmed")
    source_doc = Column(String(255), default="")
    evidence_quote = Column(Text, default="")
    project = relationship("Project", back_populates="requirements")

class Conflict(Base):
    __tablename__ = "conflicts"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    title = Column(String(255), nullable=False)
    severity = Column(String(20), default="High")
    requirement_a = Column(Text, default="")
    requirement_b = Column(Text, default="")
    source_a = Column(String(255), default="")
    source_b = Column(String(255), default="")
    quote_a = Column(Text, default="")
    quote_b = Column(Text, default="")
    explanation = Column(Text, default="")
    status = Column(String(32), default="Open")
    resolution_reason = Column(Text, default="")
    project = relationship("Project", back_populates="conflicts")

class ClarificationQuestion(Base):
    __tablename__ = "clarification_questions"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    question = Column(Text, nullable=False)
    category = Column(String(64), default="Functional requirements")
    priority = Column(String(20), default="High")
    why_needed = Column(Text, default="")
    original_requirement = Column(Text, default="")
    status = Column(String(32), default="Pending")
    client_answer = Column(Text, default="")
    client_decision = Column(String(32), default="")
    client_comments = Column(Text, default="")
    decided_by = Column(String(128), default="")
    decided_at = Column(DateTime, nullable=True)
    project = relationship("Project", back_populates="questions")

class ScopeBaseline(Base):
    __tablename__ = "scope_baselines"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    version = Column(String(20), nullable=False)
    status = Column(String(32), default="Draft")
    approved_by = Column(String(128), default="")
    approved_at = Column(DateTime, nullable=True)
    requirements_json = Column(Text, default="[]")
    project = relationship("Project", back_populates="baselines")

class ChangeRequest(Base):
    __tablename__ = "change_requests"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    request_text = Column(Text, nullable=False)
    classification = Column(String(64), default="New Scope")
    explanation = Column(Text, default="")
    estimated_hours = Column(Float, default=0.0)
    estimated_days = Column(Float, default=0.0)
    estimated_cost = Column(Float, default=0.0)
    assumptions_json = Column(Text, default="[]")
    approval_status = Column(String(32), default="Pending Approval")
    approved_by = Column(String(128), default="")
    approved_at = Column(DateTime, nullable=True)
    project = relationship("Project", back_populates="change_requests")

class ProjectActivity(Base):
    __tablename__ = "project_activities"
    id = Column(String(64), primary_key=True)
    project_id = Column(String(64), ForeignKey("projects.id"), nullable=False)
    actor = Column(String(128), default="System")
    action = Column(Text, nullable=False)
    created_at = Column(DateTime, default=utcnow)
    project = relationship("Project", back_populates="activities")
