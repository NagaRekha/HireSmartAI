PRODUCT_COMPANIES = [

    "Synopsys",

    "Qualcomm",

    "NVIDIA",

    "Intel",

    "AMD",

    "Apple",

    "Google",

    "Microsoft",

    "Samsung",

    "Cadence",

    "MediaTek",

    "Broadcom"
]


def analyze_company(companies):

    product = []

    service = []

    for company in companies:

        found = False

        for p in PRODUCT_COMPANIES:

            if p.lower() in company["company"].lower():

                product.append(company["company"])

                found = True

                break

        if not found:

            service.append(company["company"])

    return {

        "product_companies": product,

        "service_companies": service,

        "product_company_count": len(product)
    }