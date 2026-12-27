#!/usr/bin/perl

#======================================================================
# Turtle Firewall webmin module
#
# Copyright (c) 2001-2027 Andrea Frigido <andrea@frisoft.it>
# You may distribute under the terms of either the GNU General Public
# License
#======================================================================

require './turtlefirewall-lib.pl';

&ui_print_header( "$icons{ICON}{IMAGE}$text{'index_icon_ndpirisks'}", $text{'title'}, "" );

&LoadNdpiRisks($fw);
&showNdpiRisks();
print "<br><br>";

&ui_print_footer('list_items.cgi',$text{'index_items'});

#============================================================================

sub showNdpiRisks {
	my @tds = ( "width=5%", "width=30%", "width=65%" );
	print &ui_columns_start([ "<b>$text{'id'}</b>", "<b>$text{'description'}</b>", "<b>$text{'severity'}</b>" ], 100, 0, \@tds);
        my @ndpirisks = $fw->GetNdpiRisksList();
	foreach $id (sort { $a <=> $b } @ndpirisks) {
		my %ndpirisk = $fw->GetNdpiRisk($id);
	        print &ui_columns_row([ "$icons{RISK}{IMAGE}$id", "$icons{DESCRIPTION}{IMAGE}$ndpirisk{'DESCRIPTION'}", "$ndpirisk{'SEVERITY'}" ], \@tds);
        }
	print &ui_columns_end();
}
