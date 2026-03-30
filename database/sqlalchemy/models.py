# this file is gonna have all of the python classes that map to the sql tables 
# these are just the orm mappings 

from sqlalchemy import Column, String, Integer, Float, Text, TIMESTAMP, Date, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime, date
import uuid

# Base class for all ORM models
Base = declarative_base()

class Institution(Base):
    """Institution entity."""
    __tablename__ = "institution"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    code = Column(Text, nullable=False, unique=True)
    timezone = Column(Text, nullable=True)

    # Relationships
    courses = relationship("Course", back_populates="institution", cascade="all, delete-orphan")


class Course(Base):
    """Course entity (abstract course identity)."""
    __tablename__ = "course"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    institution_id = Column(UUID(as_uuid=True), ForeignKey("institution.id"), nullable=False)
    course_code = Column(Text, nullable=False)
    title = Column(Text, nullable=True)
    credits = Column(Integer, nullable=True)
    contact_hours = Column(Integer, nullable=True)

    institution = relationship("Institution", back_populates="courses")
    outlines = relationship("CourseOutline", back_populates="course", cascade="all, delete-orphan")


class CourseOutline(Base):
    """Course outline entity (CENTER ENTITY)."""
    __tablename__ = "course_outline"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    course_id = Column(UUID(as_uuid=True), ForeignKey("course.id"), nullable=False)
    term = Column(Text, nullable=False)
    year = Column(Integer, nullable=True)
    source_type = Column(Text, nullable=True)
    raw_text = Column(Text, nullable=True)
    extracted_at = Column(TIMESTAMP, nullable=True)

    course = relationship("Course", back_populates="outlines")
    versions = relationship("OutlineVersion", back_populates="outline", cascade="all, delete-orphan")


class OutlineVersion(Base):
    """Immutable outline version."""
    __tablename__ = "outline_version"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_id = Column(UUID(as_uuid=True), ForeignKey("course_outline.id"), nullable=False)
    version_number = Column(Integer, nullable=False)
    created_by = Column(Text, nullable=True)
    created_at = Column(TIMESTAMP, nullable=False, default=datetime.utcnow)
    is_active = Column(Boolean, default=False)
    confidence_score = Column(Float, nullable=True)
 
    outline = relationship("CourseOutline", back_populates="versions")
    weeks = relationship("Week", back_populates="outline_version", cascade="all, delete-orphan")
    activities = relationship("Activity", back_populates="outline_version", cascade="all, delete-orphan")
    learning_outcomes = relationship("LearningOutcome", back_populates="outline_version", cascade="all, delete-orphan")
    constraints = relationship("Constraint", back_populates="outline_version", cascade="all, delete-orphan")
    change_logs = relationship("VersionChangeLog", back_populates="version", cascade="all, delete-orphan")


class VersionChangeLog(Base):
    """Version change log for audit trail."""
    __tablename__ = "version_change_log"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    change_summary = Column(Text, nullable=True)
    reasoning_snapshot = Column(Text, nullable=True)
    approved_by = Column(Text, nullable=True)
    approved_at = Column(TIMESTAMP, nullable=True)

    version = relationship("OutlineVersion", back_populates="change_logs")


class Week(Base):
    """Week entity within an outline version."""
    __tablename__ = "week"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    week_number = Column(Integer, nullable=False)
    start_date = Column(Date, nullable=True)
    is_vacation = Column(Boolean, default=False)
    load_score = Column(Float, nullable=True)
    topics = Column(Text, nullable=True)

    # Relationships
    outline_version = relationship("OutlineVersion", back_populates="weeks")
    activities = relationship("Activity", secondary="activity_week", back_populates="weeks")
    assessments_due = relationship("Assessment", back_populates="due_week")


class Activity(Base):
    """Activity entity (lectures, labs, discussions, workshops)."""
    __tablename__ = "activity"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    title = Column(Text, nullable=True)
    activity_type = Column(Text, nullable=True)
    description = Column(Text, nullable=True)

    # Relationships
    outline_version = relationship("OutlineVersion", back_populates="activities")
    weeks = relationship("Week", secondary="activity_week", back_populates="activities")
    assessment = relationship("Assessment", back_populates="activity", uselist=False)
    learning_outcomes = relationship("LearningOutcome", secondary="outcome_activity", back_populates="activities")


class Assessment(Base):
    """Assessment entity (graded subset of Activity)."""
    __tablename__ = "assessment"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    activity_id = Column(UUID(as_uuid=True), ForeignKey("activity.id"), nullable=False, unique=True)
    assessment_type = Column(Text, nullable=True)
    weight = Column(Float, nullable=True)
    due_week_id = Column(UUID(as_uuid=True), ForeignKey("week.id"), nullable=True)
    grading_method = Column(Text, nullable=True)

    # Relationships
    activity = relationship("Activity", back_populates="assessment")
    due_week = relationship("Week", back_populates="assessments_due")


class LearningOutcome(Base):
    """Learning outcome entity."""
    __tablename__ = "learning_outcome"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    outcome_code = Column(Text, nullable=True)
    description = Column(Text, nullable=True)

    # Relationships
    outline_version = relationship("OutlineVersion", back_populates="learning_outcomes")
    activities = relationship("Activity", secondary="outcome_activity", back_populates="learning_outcomes")


class OutcomeActivity(Base):
    """Junction table for LearningOutcome and Activity many-to-many."""
    __tablename__ = "outcome_activity"

    outcome_id = Column(UUID(as_uuid=True), ForeignKey("learning_outcome.id"), primary_key=True)
    activity_id = Column(UUID(as_uuid=True), ForeignKey("activity.id"), primary_key=True)


class ActivityWeek(Base):
    """Junction table for Activity and Week many-to-many."""
    __tablename__ = "activity_week"

    activity_id = Column(UUID(as_uuid=True), ForeignKey("activity.id"), primary_key=True)
    week_id = Column(UUID(as_uuid=True), ForeignKey("week.id"), primary_key=True)


class Constraint(Base):
    """Constraint entity for validation rules."""
    __tablename__ = "constraint"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    constraint_type = Column(Text, nullable=False)
    target_entity_type = Column(Text, nullable=True)
    target_entity_id = Column(UUID(as_uuid=True), nullable=True)
    parameters = Column(JSONB, nullable=True)
    is_hard = Column(Boolean, default=True)
    description = Column(Text, nullable=True)

    # Relationships
    outline_version = relationship("OutlineVersion", back_populates="constraints")


class Prerequisite(Base):
    """Prerequisite relationship between activities (e.g., Activity A requires Activity B)."""
    __tablename__ = "prerequisite"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    outline_version_id = Column(UUID(as_uuid=True), ForeignKey("outline_version.id"), nullable=False)
    activity_id = Column(UUID(as_uuid=True), ForeignKey("activity.id"), nullable=False)
    required_activity_id = Column(UUID(as_uuid=True), ForeignKey("activity.id"), nullable=False)
    prerequisite_type = Column(Text, nullable=True)  # "must_complete", "must_occur_before", "recommended"
    description = Column(Text, nullable=True)
    is_hard = Column(Boolean, default=True)
    source_ref_file_type = Column(Text, nullable=True)
    source_ref_page = Column(Integer, nullable=True)
    source_ref_block_index = Column(Integer, nullable=True)

    # Relationships
    outline_version = relationship("OutlineVersion", back_populates="prerequisites")
    activity = relationship("Activity", foreign_keys=[activity_id], backref="prerequisites")
    required_activity = relationship("Activity", foreign_keys=[required_activity_id], backref="required_by")