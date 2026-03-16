from lxml import html
import re
from pprint import pprint


def parser(text):
    tree = html.fromstring(text)
    info=[]
    result ={}
    result["Name"]=tree.xpath('string(//h1[@class="HeroBanner-title Heading--lead"])').strip()
    result["MapUrl"]=tree.xpath('string(//a[contains(@class,"directions")]/@href)').strip()
    result["street"]=tree.xpath('string(//span[contains(@class,"street")])').strip()
    result["city"]=tree.xpath('string(//span[contains(@class,"city")])').strip()
    result["postalCode"] = tree.xpath('string(//span[contains(@class,"postal")])').strip()
    result["country"] = tree.xpath('string(//abbr[contains(@class,"country")])').strip()
    result["Phone"] = tree.xpath('string(//a[contains(@class,"main-number")])').strip()
    result["DeliveryOption"]=[]
    for delivery in tree.xpath('//a[contains(@class,"delivery")]'):
        result["DeliveryOption"].append(
            delivery.xpath('string(./@href)').strip()
        )
    result["Services"]=[]
    for operatings in tree.xpath('//li[@class="LocationInfo-service"]'):

        result["Services"].append(
            operatings.xpath('string(.//span[contains(@itemprop,"amenityFeature")])').strip()
    )
    res_hours={}
    rows = tree.xpath('.//tr[contains(@class,"c-location-hours-details-row")]')
    for row in rows:
        day= row.xpath('string(.//td[@class="c-location-hours-details-row-day"])').strip()
        open_t = re.sub(r'\s+', ' ', row.xpath('string(.//span[contains(@class,"instance-open")])').strip())
        close_t = re.sub(r'\s+', ' ', row.xpath('string(.//span[contains(@class,"instance-close")])').strip())
        res_hours[day] = f"{open_t} - {close_t}"
    result["Restimings"]=res_hours
    drive_through={}
    for row in rows:
        day= row.xpath('string(.//td[@class="c-location-hours-details-row-day"])').strip()
        open_t = re.sub(r'\s+', ' ', row.xpath('string(.//span[contains(@class,"instance-open")])').strip())
        close_t = re.sub(r'\s+', ' ', row.xpath('string(.//span[contains(@class,"instance-close")])').strip())
        drive_through[day] = f"{open_t} - {close_t}"
    result["driveThroughtimings"]=drive_through
    info.append(result)

    return info

