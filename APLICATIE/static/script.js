function sendPhoto()
{
    console.log('sendPhoto() called');
    const fileInput = document.getElementById('file-input');
    const file = fileInput.files[0];

    if (!file) {
    alert("Please select a file.");
    return;
    }
    console.log('photo: ',file);
    const formData = new FormData();
    formData.append('photo', file);
    loadPhoto(formData);
}

function loadPhoto(pictureData)
{
    fetch('http://127.0.0.1:5501/photo', {
        method: 'POST',
        body: pictureData,
    })
        .then((response) => response)
        .then((data) => {
            console.log('datar:', data);
            document.getElementById("result").textContent = data.message;
        })
        .catch((error) => {
            console.error('Error submitting report:', error);
            document.getElementById("result").textContent = error.message;
        });
}