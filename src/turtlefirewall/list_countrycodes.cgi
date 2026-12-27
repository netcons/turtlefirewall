#!/usr/bin/perl

#======================================================================
# Turtle Firewall webmin module
#
# Copyright (c) 2001-2027 Andrea Frigido <andrea@frisoft.it>
# You may distribute under the terms of either the GNU General Public
# License
#======================================================================

require './turtlefirewall-lib.pl';
&ReadParse();

&ui_print_header( "$icons{ICON}{IMAGE}$text{'index_icon_countrycodes'}", $text{'title'}, "" );

&LoadCountryCodes($fw);
&showCountryCodes();
print "<br><br>";

&ui_print_footer('list_items.cgi',$text{'index_items'});

#============================================================================

sub showCountryCodes {
	my @tds = ( "width=5%", "width=95%" );
	print &ui_columns_start([ "<b>$text{'name'}</b>", "<b>$text{'description'}</b>" ], 100, 0, \@tds);
        my @countrycodes = $fw->GetCountryCodesList();
	foreach my $name (@countrycodes) {
		my %countrycode = $fw->GetCountryCode($name);
	        print &ui_columns_row([ "$icons{COUNTRYCODE}{IMAGE}$name", "$icons{DESCRIPTION}{IMAGE}$countrycode{'DESCRIPTION'}" ], \@tds);
        }
	print &ui_columns_end();
}
