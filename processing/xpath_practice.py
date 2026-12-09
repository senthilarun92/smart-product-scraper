from xml.etree import ElementTree as ET
import elementpath

html_data = """
<books>
    <book>
        <name>Python Basics</name>
        <price>450</price>
        <rating>Five</rating>
    </book>
    <book>
        <name>Web Scraping Guide</name>
        <price>550</price>
        <rating>Four</rating>
    </book>
</books>
"""

root = ET.fromstring(html_data)

names = elementpath.select(root, "//book/name/text()")
prices = elementpath.select(root, "//book/price/text()")

print("Book names:", names)
print("Book prices:", prices)
