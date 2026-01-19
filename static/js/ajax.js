$(document).ready(function(){
    console.log('Ajax Loaded Successfully.')

    $('#saveproductBtn').click(function(event){
        event.preventDefault();
        console.log('Button Clicked Successfully.')

        const product_id = $("#product_id").val();
        const product_name = $("#product_name").val().trim();
        const product_desc = $("#product_desc").val().trim();
        const product_price = $("#product_price").val().trim();
        const csrf_token = $("input[name=csrfmiddlewaretoken]").val();

        console.log('Product ID:', product_id); // Debug ke liye

        $.ajax({
            url: product_id ? `/edit/${product_id}/` : `/add/`,
            method: 'POST',
            data: {
                product_name: product_name,
                product_desc: product_desc,
                product_price: product_price,
                csrfmiddlewaretoken: csrf_token
            },
            success: function(response){
                // Clear form only if adding new product
                if (!product_id) {
                    $("#product_name").val("");
                    $("#product_desc").val("");
                    $("#product_price").val("");
                }

                $("#acknowledge").text(response.message)
                    .css('color', 'green')
                    .fadeIn().delay(3000).fadeOut();

                // Update product list if exists on page
                if ($('#productList').length) {
                    $('#productList').html(response.products);
                }
            },
            error: function(error){
                const errMsg = error.responseJSON?.message || 'An Error Occurred';
                $('#acknowledge').text(errMsg)
                    .css('color', 'red')
                    .fadeIn().delay(3000).fadeOut();
            }
        });
    });

    $(document).on('click', '.delete-btn', function(event){
        event.preventDefault();
        const product_id = $(this).data('id');
        const csrf_token = $("input[name=csrfmiddlewaretoken]").val();

        if(!confirm('Are You Sure To Delete This Item?'))
            return;

        $.ajax({
            url: `/delete/${product_id}/`,
            method: 'POST',
            data: {
                csrfmiddlewaretoken: csrf_token
            },
            success: function(response){
                $('#acknowledge').text(response.message)
                    .css("color", 'green')
                    .fadeIn().delay(3000).fadeOut();

                $('#productList').html(response.products);
            },
            error: function(error){
                const errMsg = error.responseJSON?.message || 'Failed To Delete The Product';
                $('#acknowledge').text(errMsg)
                    .css("color", 'red')
                    .fadeIn().delay(3000).fadeOut();
            }
        });
    });
});