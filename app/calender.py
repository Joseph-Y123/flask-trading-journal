def for_calender(trades):
    calender_pnl = {}
    calender = []

    for t in trades:
        prev_day = t.exit_date.strftime('%Y-%m-%d')

        if t.exit_date is not None and t.price_exit is not None:
            if t.status.lower() == 'long':
                pnl = float((t.price_exit - t.price_entry) * t.qty)
            else:
                pnl = float((t.price_entry - t.price_exit) * t.qty)
           

        if prev_day in calender_pnl:
            calender_pnl[t.exit_date.strftime('%Y-%m-%d')] += pnl
        else:
            calender_pnl[t.exit_date.strftime('%Y-%m-%d')] = pnl


    for date, pnl in calender_pnl.items():
        calender.append({'start':date, 'title':str(pnl)})

    return calender