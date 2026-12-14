echo "kiem tra luc $(date)"
if 	curl -s localhost > /dev/null; then

	echo "Nginx dang chay ok"
else 
	echo "Nginx false"
fi

