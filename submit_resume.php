<?php
include 'db_connect.php';
$resume = $_POST['resume'];
mysqli_query($conn,"INSERT INTO resumes(resume_text) VALUES('$resume')");
$output = shell_exec("python match_resume.py");
echo "<h2>Job Recommendations</h2><pre>$output</pre>";
?>