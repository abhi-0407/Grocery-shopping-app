
from sql_connection import get_sql_connection 

def get_all_products(connection): 




    cursor = connection.cursor()

    query='SELECT a.product_id,a.product_name,b.unit_id,a.price_per_unit,b.unit_name FROM grocery_store.products a inner join grocery_store.unit b on a.unit_id=b.unit_id'

    cursor.execute(query)

    response=[]

    for (product_id,product_name,unit_id,price_per_unit,unit_name) in cursor:
        response.append(
            {
                'product_id': product_id,
                'product_name': product_name,
                'unit_id':unit_id,
                'price_per_unit':price_per_unit,
                'unit_name':unit_name
            }

        )

    return response

def insert_new_product(connection, product):
    cursor=connection.cursor()
    query='insert into products(product_name,unit_id,price_per_unit) values(%s,%s,%s)'
    data=(product['product_name'],product['unit_id'],product['price_per_unit'])
    cursor.execute(query,data)
    connection.commit()

    return cursor.lastrowid

def delete_product(connection, product_id):
    cursor=connection.cursor()
    query=('delete from products where product_id='+str(product_id))
    cursor.execute(query)
    connection.commit()


if __name__=='__main__':
    connection=get_sql_connection()
    print(delete_product(connection,9))