-- form the tables for all the entities 
-- UUID 128 bit number, large enough to never be duplicated 


CREATE TABLE institution (
    id UUID PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE course (
    id UUID PRIMARY KEY,
    institution_id UUID NOT NULL REFERENCES institution(id),
    course_code TEXT NOT NULL,
    title TEXT,
    credits INTEGER,
    course_hours INTEGER,
    UNIQUE(institution_id, course_code)
);
  
CREATE TABLE course_outline (
    id UUID PRIMARY KEY,
    course_id UUID NOT NULL REFERENCES course(id),
    term TEXT NOT NULL,
    year INTEGER,
    source_type TEXT,
    raw_text TEXT,
    extracted_at TIMESTAMP
);

-- this will hold every version of the outline 
-- all of the tables below reference this
CREATE TABLE outline_version (
    id UUID PRIMARY KEY,
    outline_id UUID NOT NULL REFERENCES course_outline(id),
    version_number INT NOT NULL,
    created_by TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT false,
    confidence_score FLOAT,
    UNIQUE(outline_id, version_number)
);

CREATE TABLE version_change_log (
    id UUID PRIMARY KEY,
    version_id UUID NOT NULL REFERENCES outline_version(id),
    change_summary TEXT,
    reasoning_snapshot TEXT,
    approved_by TEXT,
    approved_at TIMESTAMP
);

CREATE TABLE week (
    id UUID PRIMARY KEY,
    outline_version_id UUID NOT NULL REFERENCES outline_version(id),
    week_number INTEGER NOT NULL,
    start_date DATE,
    is_vacation BOOLEAN DEFAULT false,
    load_score FLOAT,
    topics TEXT
);

CREATE TABLE activity (
    id UUID PRIMARY KEY,
    outline_version_id UUID NOT NULL REFERENCES outline_version(id),
    week_id UUID REFERENCES week(id),
    title TEXT,
    activity_type TEXT,
    description TEXT
);

-- a junction table between activities and weeks - as a week can have multiple activities and an activity can span multple weeks.
CREATE TABLE activity_week (
    activity_id UUID NOT NULL REFERENCES activity(id),
    week_id UUID NOT NULL REFERENCES week(id),
    PRIMARY KEY (activity_id, week_id)
);

CREATE TABLE assessment (
    id UUID PRIMARY KEY,
    activity_id UUID NOT NULL UNIQUE REFERENCES activity(id),
    assessment_type TEXT,
    weight FLOAT,
    due_week_id UUID REFERENCES week(id),
    grading_method TEXT
);

CREATE TABLE learning_outcome (
    id UUID PRIMARY KEY,
    outline_version_id UUID NOT NULL REFERENCES outline_version(id),
    outcome_code TEXT,
    description TEXT
);

-- junction table bw outcome and activity as they have many to many relation 
CREATE TABLE outcome_activity (
    outcome_id UUID NOT NULL REFERENCES learning_outcome(id),
    activity_id UUID NOT NULL REFERENCES activity(id),
    PRIMARY KEY (outcome_id, activity_id)
);

CREATE TABLE constraint (
    id UUID PRIMARY KEY,
    outline_version_id UUID NOT NULL REFERENCES outline_version(id),
    constraint_type TEXT NOT NULL,
    target_entity_type TEXT,
    target_entity_id UUID,
    -- not sure why we have this 
    parameters JSONB,
    is_hard BOOLEAN DEFAULT true,
    description TEXT
);

CREATE TABLE prerequisite (
    id UUID PRIMARY KEY,
    outline_version_id UUID NOT NULL REFERENCES outline_version(id),
    activity_id UUID NOT NULL REFERENCES activity(id),
    required_activity_id UUID NOT NULL REFERENCES activity(id),
    prerequisite_type TEXT,  -- must_complete, must_occur_before, recommended
    description TEXT,
    is_hard BOOLEAN DEFAULT true,
    source_ref_file_type TEXT,
    source_ref_page INTEGER,
    source_ref_block_index INTEGER
);

