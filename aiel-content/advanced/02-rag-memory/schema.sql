CREATE TABLE aiel_adv_docs (
    learner_id VARCHAR2(128) NOT NULL,
    case_id VARCHAR2(32) NOT NULL,
    source_id VARCHAR2(64) NOT NULL,
    version_no NUMBER NOT NULL,
    kind VARCHAR2(16) NOT NULL,
    design VARCHAR2(1),
    is_current NUMBER(1) DEFAULT 1 NOT NULL CHECK (is_current IN (0,1)),
    passage VARCHAR2(4000) NOT NULL,
    checks_json VARCHAR2(1000) CHECK (checks_json IS JSON),
    embedding VECTOR NOT NULL,
    PRIMARY KEY (learner_id, case_id, source_id, version_no)
);
CREATE TABLE aiel_adv_sim (
    case_id VARCHAR2(32) NOT NULL,
    design VARCHAR2(1) NOT NULL,
    peak_pct NUMBER NOT NULL,
    added_kg NUMBER NOT NULL,
    source_id VARCHAR2(64) NOT NULL,
    PRIMARY KEY (case_id, design)
);
CREATE TABLE aiel_adv_reviews (
    learner_id VARCHAR2(128) NOT NULL,
    review_id VARCHAR2(32) NOT NULL,
    case_id VARCHAR2(32) NOT NULL,
    design VARCHAR2(1) NOT NULL CHECK (design IN ('A','B','C')),
    sources_json VARCHAR2(1000) NOT NULL CHECK (sources_json IS JSON),
    PRIMARY KEY (learner_id, review_id)
);
CREATE UNIQUE INDEX aiel_adv_current_plan ON aiel_adv_docs (
    CASE WHEN kind='plan' AND is_current=1 THEN learner_id END,
    CASE WHEN kind='plan' AND is_current=1 THEN case_id END,
    CASE WHEN kind='plan' AND is_current=1 THEN design END
);
