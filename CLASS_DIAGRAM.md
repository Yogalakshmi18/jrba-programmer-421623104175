

\# Task 2 – Parcel Management System Class Diagram



```mermaid

classDiagram

&#x20;   class Parcel {

&#x20;       +parcel\_id

&#x20;       +sender

&#x20;       +destination

&#x20;       +weight\_kg

&#x20;       +status

&#x20;       +history

&#x20;       +billable\_kg()

&#x20;       +charge()

&#x20;       +advance()

&#x20;       +mark\_returned()

&#x20;       +to\_dict()

&#x20;       +\_\_repr\_\_()

&#x20;   }



&#x20;   class StandardParcel {

&#x20;       +service

&#x20;       +charge()

&#x20;   }



&#x20;   class ExpressParcel {

&#x20;       +service

&#x20;       +charge()

&#x20;   }



&#x20;   class FragileParcel {

&#x20;       +service

&#x20;       +charge()

&#x20;   }



&#x20;   class Hub {

&#x20;       +name

&#x20;       +parcels

&#x20;       +add()

&#x20;       +find()

&#x20;       +parcels\_for()

&#x20;       +count\_by\_status()

&#x20;       +total\_revenue()

&#x20;       +\_\_len\_\_()

&#x20;       +\_\_iter\_\_()

&#x20;   }



&#x20;   class InvalidStatusError



&#x20;   Parcel <|-- StandardParcel

&#x20;   Parcel <|-- ExpressParcel

&#x20;   StandardParcel <|-- FragileParcel

&#x20;   Hub o-- Parcel : manages

&#x20;   Parcel ..> InvalidStatusError : raises

```



\## Design Explanation



1\. Parcel is the base class containing common parcel information and validation.

2\. StandardParcel and ExpressParcel inherit from Parcel and calculate different delivery charges.

3\. FragileParcel inherits from StandardParcel and adds an additional handling charge.

4\. Hub manages multiple parcels and supports searching, counting, and revenue calculation.

5\. InvalidStatusError handles invalid parcel status transitions.

6\. Inheritance promotes code reuse and makes the parcel management system easier to maintain.



