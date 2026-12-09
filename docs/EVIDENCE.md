# RC4 evidence contract
A string such as "trust me", or a path without a SHA-256, cannot support a rated dimension or a mandatory gate. Set evidence_root explicitly to the authorized project evidence folder; paths must be relative, contained JSON files. SHA-256 proves byte integrity, not authenticity, identity, independence or execution. Retain raw logs/screenshots and require human review of provenance.
 
Evidence locator: {"path":"tests/T1.json","sha256":"<64 hex characters>"}.
 
Task artifact: {"kind":"task","id":"T1","method":"browser","result":"pass","task":"Open dialog","expected":"Focus restored","observed":"Focus restored","gate_ids":["accessibility"]}. A task input repeats the fields plus the evidence locator. Browser behavior defaults to real browser evidence; use an explicit required_method for non-UI checks; human, assistive technology and physical device are distinct categories. Failed, pending and mismatched tasks block eligibility. Do not classify a browser task as static to bypass a test.
 
Dimension artifact: {"kind":"dimension","id":"visual","rating":3,"status":"observed","assessor":"independent_ai","rationale":"Reviewed actual screenshots at declared viewports"}. A dimension input repeats those fields (except rationale is in the artifact), adds weight and its locator. Independent AI and human are separate; self ratings cap at 3/4 and self weight is reported. Estimated and unverified records contribute no score.
 
Gate artifact: {"kind":"gate","id":"accessibility","status":"verified_pass","task_ids":["T1"]}. The gate input includes the same ID/status/task_ids and artifact locator. The evaluator checks each referenced task passed and declares the gate in its matching artifact. Required gates are critical_task, accessibility, security_privacy, data_integrity and regression. Review whether the tasks are actually sufficient; matching records do not prove full accessibility or security. Critical findings need a passed retest_task_id. Eligibility is conditional record consistency, not stable release approval.
 
Use evaluate_quality(dimensions, gates, findings, evidence_root=project_evidence, tasks=task_cases). Do not use RC3's free-text evidence. Hash actual retained JSON records with hashlib.sha256(path.read_bytes()).hexdigest(). The existing score_audit defect tally is separate. Keep original baseline weights to compare revisions.
