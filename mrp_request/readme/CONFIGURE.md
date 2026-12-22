To configure a product to automatically generate Manufacturing Requests
from procurements instead of directly create manufacturing orders you
need to:

1.  Go to the products that you want them to trigger manufacturing
    requests.
2.  Go to the *Inventory* tab.
3.  Check the box of *Manufacturing Request*.
4.  Make sure that the product is replenished through a *Manufacture* or
    *Buy* route, set either on the product, on its category or on the
    warehouse. The procurements of both kinds of rules generate a
    Manufacturing Request.

Alternatively, you can enable the *Manufacturing Request* checkbox on a
warehouse route (*Inventory \> Configuration \> Routes*). Every
procurement resolved through a *Manufacture* or *Buy* rule of that route
will generate a Manufacturing Request instead of a manufacturing or
purchase order.
