def search_for_product_api(search_param, product_api_client):
    params = {
        'search': search_param
    }
    response = product_api_client.search_for_products(params=params)
    return response


def add_to_cart_api(search_results, cart_api_client):
    post_response = None
    print(search_results)
    for result in search_results:
        data = {
            "productId": result["id"],
            "quantity": 1
        }
        print(data)
        post_response = cart_api_client.add_product_to_cart(data=data)
    return post_response
