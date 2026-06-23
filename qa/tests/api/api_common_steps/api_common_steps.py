from qa.business_logic.api.product_api import ProductAPI


def search_for_product_api(search_param, product_api_client):
    params = {
        'search': search_param
    }
    response = product_api_client.search_for_products(params=params)
    return response
