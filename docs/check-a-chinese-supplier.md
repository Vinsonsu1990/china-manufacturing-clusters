# Checking a Chinese supplier against the public record

The dataset in this repository tells you **which town makes what**. It does not tell you whether a particular company is real, whether the entity on the invoice is the entity you negotiated with, or whether the documents you were sent belong to that company. Those are separate questions, and all of them are answerable from records that the company itself had to file.

This note is the short version of that check. It is written for a buyer holding a quotation, a business licence scan and a proforma invoice.

## 1. The 18-character code is the spine

Every company registered in mainland China since 2015 carries a Unified Social Credit Code (统一社会信用代码, USCC) — 18 characters, usually written on the business licence and increasingly quoted on invoices and packing lists. It is not random:

| Position | Meaning |
|---|---|
| 1 | registering authority, e.g. market regulation, civil affairs |
| 2 | entity category — limited company, sole proprietorship, individual business, branch |
| 3–8 | administrative division code of the registering authority |
| 9–17 | the organisation code that identifies the entity |
| 18 | check digit |

Two consequences matter to a buyer:

- Positions 3–8 tell you **where the company is registered**, which is not always where the factory is. A trading company registered in a downtown district and a factory in a town two hours away can legitimately share one code — the question is which of them you are paying.
- Position 2 tells you **what kind of entity it is**. An individual business (个体工商户) and a limited company carry different liability, different invoicing behaviour and different capacity. If the licence says one and the quotation reads like the other, that is the first thing to resolve.

## 2. The four fields that have to agree

Pull the company's record — the licence scan, or a lookup by name or code — and check that these four agree across every document you have:

1. **Registered name**, in full, including any parenthetical place name. Trading names, brand names and English names are not registered names, and an invoice issued under a name that is not the registered name is a document problem even when the goods are fine.
2. **USCC**. One company, one code. Two codes for one supplier means two entities.
3. **Legal representative**. This is the person who can bind the company. It is common for the sales contact, the legal representative and the person who signs the contract to be three different people — that is fine, as long as the signature block carries the company seal of the registered entity.
4. **Registered address**. It should match the address on the licence and, ideally, the address on the export documents. A mismatch is not automatically a fraud signal — companies move and register elsewhere — but it is a question with a documentary answer.

## 3. What the scope of business does and does not prove

A licence carries a business scope (经营范围). Buyers often read it as a capability statement. It is not one: the scope is a registration formality, often written long and generically, and it does not certify that a company operates a factory, owns a production line or holds any particular certification.

What the scope is good for is narrower and still useful:

- whether **manufacturing** appears at all, versus trading or wholesale only;
- whether **export rights** (进出口) appear, since a company without them cannot export in its own name and will route the shipment through a third party — which changes who appears on the customs documents;
- whether the product family you are buying sits inside the listed activities.

## 4. Where the documents usually break

Across the disputes that reach the point of a claim, the same four gaps recur:

- **The invoice names a different entity than the contract.** Sometimes a group affiliate, sometimes a trading arm. Whoever is named on the commercial invoice is who the payment and the customs entry will follow.
- **The certification belongs to another company.** A certificate of conformity, a test report or an ISO document issued to a company name that is not the supplier's registered name is not the supplier's certificate.
- **The address on the export documents is a forwarder's.** Normal, and worth knowing before you plan a factory visit that turns out to be a warehouse.
- **The licence scan is a photo of a photo.** Resolution, seal and the issue date are the three things that decide whether a scan is usable as a record at all.

## 5. Before the deposit

The order of checks that costs least:

1. code and registered name, from the licence, checked against the invoice;
2. legal representative, matched to the contract signature block and the seal;
3. business scope, read for manufacturing and export rights rather than for adjectives;
4. the certificate holder's name, matched to the supplier's registered name;
5. only then the commercial terms — deposit, lead time, inspection, claim window.

Steps 1 to 4 are public-record questions and are answerable before any money moves. Step 5 is negotiation.

## Where this connects to the rest

- The published figures behind this repository, one anchor per trade: <https://vehun.com/cluster-figures>
- The same rows browsable by town: <https://vehun.com/cluster-directory>
- A working licence lookup by name or code: <https://vehun.com/uscc-check>
- The pre-deposit document list: <https://vehun.com/checklist>
- What a public record can and cannot settle: <https://vehun.com/verification>

Corrections to this note are welcome as an issue, the same as corrections to the data.
