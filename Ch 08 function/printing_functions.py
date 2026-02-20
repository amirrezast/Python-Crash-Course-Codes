def print_models(unprinted_designs, completed_models):
    '''
    Simulate printing each design, until none are left
    '''
    while unprinted_designs:
        current_design = unprinted_designs.pop(0)
        print(f"Printing mode: {current_design.title()}")
        completed_models.append(current_design)


def show_printed_models(completed_models):
    '''
    Show printed models
    '''

    print("\n\tPrinted models:")
    for model in completed_models:
        print(model.title())
