-- Foreign key indexes for performance
CREATE INDEX idx_course_institution_id ON course(institution_id);
CREATE INDEX idx_course_outline_course_id ON course_outline(course_id);
CREATE INDEX idx_outline_version_outline_id ON outline_version(outline_id);
CREATE INDEX idx_version_change_log_version_id ON version_change_log(version_id);
CREATE INDEX idx_week_outline_version_id ON week(outline_version_id);
CREATE INDEX idx_activity_outline_version_id ON activity(outline_version_id);
CREATE INDEX idx_activity_week_activity_id ON activity_week(activity_id);
CREATE INDEX idx_activity_week_week_id ON activity_week(week_id);
CREATE INDEX idx_assessment_activity_id ON assessment(activity_id);
CREATE INDEX idx_assessment_due_week_id ON assessment(due_week_id);
CREATE INDEX idx_learning_outcome_outline_version_id ON learning_outcome(outline_version_id);
CREATE INDEX idx_outcome_activity_outcome_id ON outcome_activity(outcome_id);
CREATE INDEX idx_outcome_activity_activity_id ON outcome_activity(activity_id);
CREATE INDEX idx_constraint_outline_version_id ON constraint(outline_version_id);
CREATE INDEX idx_prerequisite_outline_version_id ON prerequisite(outline_version_id);
CREATE INDEX idx_prerequisite_activity_id ON prerequisite(activity_id);
CREATE INDEX idx_prerequisite_required_activity_id ON prerequisite(required_activity_id);

-- Query performance indexes
CREATE INDEX idx_institution_code ON institution(code);
CREATE INDEX idx_course_code ON course(institution_id, course_code);
CREATE INDEX idx_course_outline_term_year ON course_outline(course_id, term, year);
CREATE INDEX idx_outline_version_version_number ON outline_version(outline_id, version_number);
CREATE INDEX idx_outline_version_is_active ON outline_version(outline_id, is_active);
CREATE INDEX idx_week_week_number ON week(outline_version_id, week_number);
CREATE INDEX idx_activity_type ON activity(outline_version_id, activity_type);
