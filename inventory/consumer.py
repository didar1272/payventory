from main import redis, Product
import time
key = 'order_completed'
group = 'inventory-group'

try:
    redis.xgroup_create(key, group)
except:
    print('group already exists')

while True:
    try:
        results = redis.xreadgroup(group, key, {key: '>'}, None)
        if results != []:
            for result in results:
                obj = result[1][0][1]
                product = Product.get(obj.get('product_id'))
                print(product)
                product.quantity = product.quantity - int(obj.get('quantity'))
                product.save()
    except Exception as e:
        print(str(e))
    time.sleep(1) # the consumer will run every 1 second