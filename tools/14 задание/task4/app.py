import bottle
import redis

r = redis.Redis(host="redis", port=6379)


@bottle.route("/redis/<key>/<value>")
def redis_set(key, value):
    r.set(key, value)
    return "{}: {}".format(key, value)


@bottle.route("/redis/<key>")
def redis_get(key):
    return r.get(key)


bottle.run(host="0.0.0.0", port=1234)
