$(document).ready(function() {

    // Slider
    $('#content_function__slider').slider({
        min: 0,
        max:1,
        step: 0.1,
        slide: function(event, ui) {
            $("#content_function__vol_value").val(ui.value);
        }
    });
});

