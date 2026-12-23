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

&ui_print_header( "$icons{ICON}{IMAGE} v ".$fw->Version(), $text{'title'}, "" );

print "<br><table border=0 width=100%><tr><td><pre>";

if( $in{showiptfilter} ne '' ) { 
	print qx{iptables -V 2>&1}."\n";
	print qx{iptables -L -n -v -x 2>&1};
}

if( $in{showiptnat} ne '' ) {
	print qx{iptables -V 2>&1}."\n";
       	print qx{iptables -t nat -L -n -v -x 2>&1};
}

if( $in{showiptmangle} ne '' ) {
	print qx{iptables -V 2>&1}."\n";
       	print qx{iptables -t mangle -L -n -v -x 2>&1};
}

if( $in{showiptraw} ne '' ) {
	print qx{iptables -V 2>&1}."\n";
       	print qx{iptables -t raw -L -n -v -x 2>&1};
}

if( $in{showconntrack} ne '' ) {
       	print qx{/usr/sbin/conntrack -V 2>&1}."\n";
       	print qx{/usr/sbin/conntrack -L -o extended};
}

if( $in{flushconntrack} ne '' ) {
       	print qx{/usr/sbin/conntrack -F 2>&1};
}

print "</pre></td></tr></table>";

print "<br>\n";

&ui_print_footer('index.cgi',$text{'index'});
